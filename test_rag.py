
import ollama
import re

from app.retrieval import hybrid_search
from app.reranking import rerank_chunks

# query = "What is the admission application deadline?"
# query = "What is the exact date of the admission deadline?"
conversation_history = []
while True:
    query = input("\nYou: ").strip()

    if query.lower() in {"exit", "quit"}:
        print("CampusGPT: Goodbye!")
        break

    candidates = hybrid_search(
        query,
        top_k=10,
        category="admissions"
    )

    chunks = rerank_chunks(
    query,
    candidates,
    top_k=3
)

    chunks = [
    chunk for chunk in chunks
    if chunk[4] >= 0
]
    if not chunks:
        print("\nCampusGPT: I couldn't find relevant information in the available documents.")
        continue

    print("\nRetrieved Chunk Metadata:")

    for chunk in chunks:
        print(chunk)

    context = ""

    for index, (text, document, page, rrf_score, rerank_score) in enumerate(chunks, start=1):
        context += (
            f"[{index}]\n"
            f"Source: {document}, Page: {page}\n"
            f"Content: {text}\n\n"
        )
    user_message = {
    "role": "user",
    "content": f"Context:\n{context}\nQuestion: {query}"
}
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[
    {
        "role": "system",
        "content": (
            "You are CampusGPT, a college knowledge assistant. "
            "Answer using only the provided context. "
            "Cite supporting chunks using labels such as [1] or [2]. "
            "Do not invent citation labels, sources, or page numbers. "
            "If the context does not contain the answer, " 
            "say you could not find the information " 
            "in the available documents."
            "Give concise, direct answers without repeating the question. "
"Do not make vague or redundant statements. "
        )
    },
    *conversation_history[-6:],
    user_message
]
    )
    # conversation_history.append(user_message)
    conversation_history.append({
    "role": "user",
    "content": query
})

    conversation_history.append({
        "role": "assistant",
        "content": response["message"]["content"]
    })
    conversation_history = conversation_history[-6:]
    answer = response["message"]["content"]

    print("\nCampusGPT Answer:\n")
    print(answer)

    print("\nSources:\n")

    cited_ids = sorted(
        {int(match) for match in re.findall(r"\[(\d+)\]", answer)}
    )

    for citation_id in cited_ids:
        if 1 <= citation_id <= len(chunks):
            _, document, page, _, _ = chunks[citation_id - 1]
            print(f"[{citation_id}] {document}, Page {page}")