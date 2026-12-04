# 🎓 CampusGPT

### Your College Knowledge, One Chat Away.

**CampusGPT** is a locally running, AI-powered college knowledge
assistant built using **Retrieval-Augmented Generation (RAG)**.

It enables students to ask natural-language questions about college
documents and receive context-aware answers grounded in uploaded
content, along with source citations.

Administrators can upload, categorize, view, and manage PDF documents
through a dedicated dashboard.

The goal is simple: make college information easier to access, search,
and understand.

------------------------------------------------------------------------

## ✨ Features

-   📄 **PDF Ingestion:** Extracts text from uploaded PDF documents and
    prepares it for retrieval.
-   🧠 **Semantic Search:** Uses sentence embeddings to identify
    relevant content based on meaning.
-   🗄️ **Vector Database:** Stores document embeddings in PostgreSQL
    using pgvector.
-   🔎 **Hybrid Search:** Combines semantic search with keyword-based
    retrieval.
-   ⚖️ **Reciprocal Rank Fusion (RRF):** Combines ranked results from
    multiple retrieval methods.
-   🎯 **Cross-Encoder Reranking:** Refines retrieved results to improve
    relevance.
-   🤖 **AI-Powered Answers:** Generates context-aware responses using
    Qwen 2.5 3B through Ollama.
-   📚 **Source Citations:** Provides document and page references to
    help users verify answers.
-   💬 **Student Chat:** Offers a conversational interface built with
    Streamlit.
-   ⚙️ **Admin Dashboard:** Allows administrators to upload, categorize,
    view, and delete PDF documents.

------------------------------------------------------------------------

## 📸 Application Screenshots

### Student Chat

Ask questions about college documents and receive context-aware answers with source citations.

![CampusGPT Student Chat](screenshots/student-chat.webp)

### Admin Dashboard

Upload, categorize, index, and manage college PDF documents through the admin dashboard.

![CampusGPT Admin Dashboard](screenshots/admin-dashboard.webp)


## 🏗️ System Architecture

CampusGPT follows a Retrieval-Augmented Generation pipeline.

``` mermaid
flowchart TD
    A[College PDF Documents] --> B[PDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[Embedding Generation]
    D --> E[(PostgreSQL + pgvector)]

    F[Student Query] --> G[Hybrid Search]
    E --> G
    G --> H[Reciprocal Rank Fusion]
    H --> I[Cross-Encoder Reranking]
    I --> J[Retrieved Context]
    J --> K[Ollama + Qwen 2.5 3B]
    K --> L[Grounded AI Answer]
    L --> M[Source Citations]
```

### How It Works

1.  **Document Ingestion:** PDF documents are uploaded and their text is
    extracted.
2.  **Chunking:** Extracted text is divided into smaller, manageable
    chunks.
3.  **Embedding Generation:** Sentence Transformers convert text chunks
    into numerical vector representations.
4.  **Vector Storage:** Embeddings and associated document metadata are
    stored in PostgreSQL using pgvector.
5.  **Hybrid Retrieval:** A student's query is processed through
    semantic and keyword-based search.
6.  **Rank Fusion:** Reciprocal Rank Fusion combines the results from
    both retrieval methods.
7.  **Reranking:** A Cross-Encoder reranks retrieved chunks based on
    query relevance.
8.  **Answer Generation:** Retrieved context is passed to the locally
    running Qwen model through Ollama.
9.  **Citation Generation:** The response includes references to source
    documents and page numbers.

------------------------------------------------------------------------

## 🛠️ Tech Stack

  Technology              Purpose
  ----------------------- --------------------------------------
  Python                  Core application development
  Streamlit               Interactive user interface
  PostgreSQL              Relational database
  pgvector                Vector storage and similarity search
  Sentence Transformers   Text embedding generation
  Cross-Encoder           Retrieval reranking
  Ollama                  Local LLM execution
  Qwen 2.5 3B             Answer generation
  PyMuPDF                 PDF text extraction

------------------------------------------------------------------------

## ⚙️ Prerequisites

Make sure the following are installed:

-   Python 3.11 or later
-   PostgreSQL
-   PostgreSQL pgvector extension
-   Ollama

Download the required language model:

``` bash
ollama pull qwen2.5:3b
```

------------------------------------------------------------------------

## 🚀 Getting Started

Follow these steps to run CampusGPT locally.

### 1. Clone the Repository

``` bash
git clone https://github.com/Chetan0401007/CampusGPT.git
cd CampusGPT
```

### 2. Create a Virtual Environment

``` bash
python -m venv .venv
```

Activate it on Windows PowerShell:

``` powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

``` bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file from the example:

``` powershell
Copy-Item .env.example .env
```

Update the database connection details and admin credentials in `.env`.

**Important:** Never commit your actual `.env` file or expose your
credentials.

### 5. Configure PostgreSQL

-   Create a database named `campus_gpt`.
-   Ensure the pgvector extension is installed and available.
-   Configure database credentials in your `.env` file.

### 6. Start Ollama

Make sure Ollama is running and the `qwen2.5:3b` model has been
downloaded.

### 7. Launch CampusGPT

``` bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

------------------------------------------------------------------------

## 📂 Project Structure

``` text
CampusGPT/
│
├── app.py
│
├── app/
│   ├── database.py
│   ├── documents.py
│   ├── embeddings.py
│   ├── ingestion.py
│   ├── chunking.py
│   ├── retrieval.py
│   ├── reranking.py
│   ├── pipeline.py
│   ├── store.py
│   └── schema.sql
│
├── data/
│   └── uploads/
│
├── evaluation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

*Note: This structure highlights the main application files. Uploaded
documents, local environment files, and virtual environments are
excluded from version control.*

------------------------------------------------------------------------

## 🧠 Key Learning Outcomes

Building CampusGPT provided hands-on experience with:

-   Designing a Retrieval-Augmented Generation architecture.
-   Working with semantic search and vector databases.
-   Generating embeddings and understanding similarity search.
-   Implementing hybrid retrieval strategies.
-   Combining search results using Reciprocal Rank Fusion.
-   Improving retrieval relevance through Cross-Encoder reranking.
-   Building context-aware prompts and grounded AI responses.
-   Integrating PostgreSQL with Python applications.
-   Processing and indexing PDF documents.
-   Running language models locally using Ollama.

------------------------------------------------------------------------

## 🔐 Privacy & Cost

CampusGPT uses locally hosted language models through Ollama for its
answer-generation workflow.

-   No paid LLM API is required for answer generation.
-   Uploaded documents are stored locally.
-   Database credentials are configured through environment variables.
-   Sensitive configuration files and uploaded documents should not be
    committed to the public repository.

------------------------------------------------------------------------

## 🚧 Future Improvements

Potential areas for further development:

-   Improved retrieval accuracy and evaluation.
-   Support for additional document formats.
-   More advanced document filtering and search.
-   Conversation history and contextual follow-up questions.
-   Deployment for access across a college network.

------------------------------------------------------------------------

## 👨‍💻 Author

**Chetan Yadav**

-   GitHub: [@Chetan0401007](https://github.com/Chetan0401007)
-   Project: [CampusGPT](https://github.com/Chetan0401007/CampusGPT)

Built as a hands-on project to explore practical AI engineering,
information retrieval, and Retrieval-Augmented Generation.

------------------------------------------------------------------------

⭐ If you find this project interesting, consider giving the repository
a star!
