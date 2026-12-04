
import os
import re

import ollama
import streamlit as st
from dotenv import load_dotenv

from app.database import initialize_schema
from app.documents import (
    delete_document,
    list_categories,
    list_documents,
    save_and_ingest_upload,
)
from app.reranking import rerank_chunks
from app.retrieval import hybrid_search


load_dotenv()

st.set_page_config(
    page_title="CampusGPT",
    page_icon="🎓",
    layout="centered",
)


@st.cache_resource(show_spinner=False)
def setup_database():
    initialize_schema()


def sources_for_answer(answer, chunks):
    cited_ids = sorted(
        {
            int(match)
            for match in re.findall(r"\[(\d+)\]", answer)
        }
    )

    return [
        {
            "label": index,
            "document": chunks[index - 1][1],
            "page": chunks[index - 1][2],
        }
        for index in cited_ids
        if 1 <= index <= len(chunks)
    ]


def render_sources(sources):
    if sources:
        with st.expander("📚 Sources", expanded=False):
            for source in sources:
                st.markdown(
                    f"[{source['label']}] 📄 "
                    f"**{source['document']}**, "
                    f"page {source['page']}"
                )


def render_chat():
    st.title("🎓 CampusGPT")

    st.caption(
        "Your AI assistant for college documents. "
        "Ask questions and get answers from the available knowledge base."
    )

    categories = list_categories()

    selected = st.selectbox(
        "Search scope",
        ["All categories", *categories],
    )

    category = None if selected == "All categories" else selected

    st.session_state.setdefault("messages", [])

    if st.sidebar.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if message["role"] == "assistant":
                render_sources(message.get("sources", []))

    question = st.chat_input("Ask a question about your college")

    if not question:
        return

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("assistant"):
        try:
            with st.spinner("Searching college documents..."):
                candidates = hybrid_search(
                    question,
                    top_k=10,
                    category=category,
                )

                chunks = (
                    rerank_chunks(
                        question,
                        candidates,
                        top_k=3,
                    )
                    if candidates
                    else []
                )

            if not chunks:
                answer = (
                    "I couldn't find enough relevant information "
                    "in the available college documents to answer "
                    "that question."
                )
                sources = []

            else:
                context = "\n\n".join(
                    f"[{index}] Source: {document}, Page: {page}\n"
                    f"Content: {text}"
                    for index, (text, document, page, _, _) in enumerate(
                        chunks,
                        start=1,
                    )
                )

                history = [
                    {
                        "role": item["role"],
                        "content": item["content"],
                    }
                    for item in st.session_state.messages[-7:-1]
                ]

                prompt = (
                    "Answer the user's question using the retrieved "
                    "college document context below.\n\n"
                    "Instructions:\n"
                    "- Give a direct, clear, and natural answer.\n"
                    "- Use simple language that is easy to understand.\n"
                    "- If the answer is present, answer confidently.\n"
                    "- Do not mention retrieval, chunks, embeddings, "
                    "or internal processing.\n"
                    "- Do not invent facts or policies.\n"
                    "- Cite supporting information using [1], [2], etc.\n"
                    "- If the context does not contain the answer, "
                    "say so briefly and honestly.\n\n"
                    f"Retrieved context:\n{context}\n\n"
                    f"Question: {question}"
                )

                response = ollama.chat(
                    model="qwen2.5:3b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are CampusGPT, a helpful and "
                                "reliable college knowledge assistant. "
                                "Your goal is to provide clear, useful, "
                                "and trustworthy answers based on "
                                "college documents. Never fabricate "
                                "information, sources, page numbers, "
                                "or citation labels."
                            ),
                        },
                        *history,
                        {
                            "role": "user",
                            "content": prompt,
                        },
                    ],
                )

                answer = response["message"]["content"].strip()

                sources = sources_for_answer(
                    answer,
                    chunks,
                )

            st.markdown(answer)

            render_sources(sources)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer,
                    "sources": sources,
                }
            )

        except Exception:
            st.error(
                "CampusGPT couldn't complete your request. "
                "Please try again in a moment."
            )


def render_admin():
    st.title("Admin dashboard")

    configured_password = os.getenv("ADMIN_PASSWORD")

    if not configured_password:
        st.warning(
            "Set ADMIN_PASSWORD in your .env file "
            "before using document administration."
        )
        return

    if not st.session_state.get("admin_authenticated", False):
        password = st.text_input(
            "Admin password",
            type="password",
        )

        if st.button("Sign in"):
            if password == configured_password:
                st.session_state.admin_authenticated = True
                st.rerun()

            st.error("Incorrect password.")

        return

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Upload a college document")

        upload = st.file_uploader(
            "PDF only (20 MB maximum)",
            type=["pdf"],
        )

        category = st.text_input(
            "Category",
            value="general",
            max_chars=50,
        )

        if st.button(
            "Upload and index",
            type="primary",
            disabled=upload is None,
        ):
            clean_category = category.strip().lower()

            if not re.fullmatch(
                r"[a-z0-9][a-z0-9 _-]{0,49}",
                clean_category,
            ):
                st.error(
                    "Use a category beginning with a letter "
                    "or number (up to 50 characters)."
                )

            else:
                try:
                    with st.spinner(
                        "Extracting text and building embeddings..."
                    ):
                        _, chunk_count = save_and_ingest_upload(
                            upload,
                            clean_category,
                        )

                    st.success(
                        f"Document indexed: {chunk_count} chunks added."
                    )

                except Exception:
                    st.error(
                        "The document could not be indexed. "
                        "Please check the PDF and try again."
                    )

    with right:
        if st.button("Sign out"):
            st.session_state.admin_authenticated = False
            st.rerun()

    st.subheader("Managed documents")

    try:
        documents = list_documents()

    except Exception:
        st.error("Could not load the document list.")
        return

    if not documents:
        st.info(
            "No uploaded documents yet. "
            "Existing legacy chunks remain searchable "
            "but are not listed here."
        )
        return

    for (
        document_id,
        name,
        doc_category,
        status,
        chunk_count,
        created_at,
        error,
    ) in documents:

        with st.container(border=True):
            info, action = st.columns([4, 1])

            with info:
                st.markdown(f"**{name}**")

                st.caption(
                    f"{doc_category} · {status} · "
                    f"{chunk_count} chunks · "
                    f"{created_at:%Y-%m-%d %H:%M}"
                )

                if error:
                    st.caption(f"Error: {error}")

            with action:
                if st.button(
                    "Delete",
                    key=f"delete_{document_id}",
                ):
                    try:
                        delete_document(document_id)

                        st.success(
                            f"Deleted {name} and its indexed chunks."
                        )

                        st.rerun()

                    except Exception:
                        st.error(
                            "The document could not be deleted."
                        )


try:
    setup_database()

    section = st.sidebar.radio(
        "CampusGPT",
        ["Student chat", "Admin dashboard"],
    )

    if section == "Student chat":
        render_chat()

    else:
        render_admin()

except Exception:
    st.error(
        "CampusGPT could not connect to its database. "
        "Confirm PostgreSQL is running and your .env "
        "settings are correct."
    )