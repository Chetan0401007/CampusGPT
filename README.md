🎓 CampusGPT



An AI-powered college knowledge assistant built using Retrieval-Augmented Generation (RAG).



CampusGPT allows students to ask questions about college documents and receive context-aware answers with source citations. Administrators can upload and manage PDF documents through a dedicated dashboard.



✨ Features



PDF Ingestion: Extracts and processes text from uploaded PDF documents.



Semantic Search: Uses sentence embeddings to find relevant information.



Vector Database: Stores and searches document embeddings using PostgreSQL and pgvector.



Hybrid Search: Combines semantic and keyword-based retrieval.



Reciprocal Rank Fusion (RRF): Combines results from multiple retrieval methods.



Cross-Encoder Reranking: Improves the relevance of retrieved results.



AI-Powered Answers: Generates responses using a locally running Qwen 2.5 3B model through Ollama.



Source Citations: Provides document and page references for answers.



Student Chat Interface: A Streamlit-based conversational interface.



Admin Dashboard: Upload, categorize, view, and delete PDF documents.



🛠️ Tech Stack



Technology



Purpose



Python



Core development



Streamlit



User interface



PostgreSQL



Database



pgvector



Vector storage and similarity search



Sentence Transformers



Text embeddings



Ollama



Local LLM execution



Qwen 2.5 3B



Answer generation



PyMuPDF



PDF text extraction



🏗️ Architecture



&#x20;         College PDF Documents

&#x20;                   |

&#x20;                   v

&#x20;            PDF Extraction

&#x20;                   |

&#x20;                   v

&#x20;             Text Chunking

&#x20;                   |

&#x20;                   v

&#x20;            Embeddings

&#x20;                   |

&#x20;                   v

&#x20;         PostgreSQL + pgvector

&#x20;                   |

&#x20;                   v

&#x20;            Student Query

&#x20;                   |

&#x20;                   v

&#x20;             Hybrid Search

&#x20;                   |

&#x20;                   v

&#x20;         Reciprocal Rank Fusion

&#x20;                   |

&#x20;                   v

&#x20;            Cross-Encoder

&#x20;              Reranking

&#x20;                   |

&#x20;                   v

&#x20;          Retrieved Context

&#x20;                   |

&#x20;                   v

&#x20;            Ollama + Qwen

&#x20;                   |

&#x20;                   v

&#x20;         Grounded AI Answer

&#x20;                   |

&#x20;                   v

&#x20;          Source Citations



⚙️ Prerequisites



Before running CampusGPT, install:



Python 3.11+



PostgreSQL



PostgreSQL pgvector extension



Ollama



Pull the local language model:



ollama pull qwen2.5:3b



🚀 Installation



1\. Clone the repository



git clone https://github.com/Chetan0401007/CampusGPT.git

cd CampusGPT



2\. Create a virtual environment



python -m venv .venv



Activate it on Windows:



.venv\\Scripts\\Activate.ps1



3\. Install dependencies



pip install -r requirements.txt



4\. Configure environment variables



Create your local .env file using the example:



Copy-Item .env.example .env



Update the database and admin credentials in .env.



5\. Configure PostgreSQL



Create a PostgreSQL database named campus\_gpt and ensure pgvector is installed and available.



6\. Start Ollama



Ensure Ollama is running and the qwen2.5:3b model is available locally.



7\. Run CampusGPT



python -m streamlit run app.py



Open the local URL displayed in your terminal.



📂 Project Structure



CampusGPT/

│

├── app.py

├── app/

│   ├── database.py

│   ├── documents.py

│   ├── retrieval.py

│   ├── reranking.py

│   └── ...

│

├── data/

│   └── uploads/

│

├── evaluation.py

├── requirements.txt

├── .env.example

├── .gitignore

└── README.md



Note: Uploaded documents and local environment files are excluded from version control.



💡 Key Learning Outcomes



Building CampusGPT helped me explore:



Retrieval-Augmented Generation (RAG) architecture.



Semantic search and vector databases.



Embedding generation and similarity search.



Hybrid retrieval and Reciprocal Rank Fusion.



Cross-Encoder reranking.



Prompt engineering and grounded generation.



Database integration and PDF processing.



Building AI applications with locally hosted language models.



🔐 Privacy and Cost



CampusGPT uses locally hosted language models through Ollama and does not require a paid LLM API for its answer-generation workflow.



Database credentials and uploaded documents should remain local and must not be committed to GitHub.



👨‍💻 Author



Chetan Yadav



GitHub: @Chetan0401007



Built as a hands-on project to explore practical AI engineering and Retrieval-Augmented Generation.

