# 🧠 Tech Stack: Psychology Research Assistant (RAG)

This document outlines a production-grade, 100% free tech stack tailored for a Python developer building an academic Research-Augmented Generation (RAG) system.

## 1. Core Language & Environment
*   **Language:** Python 3.10+
*   **Environment Management:** `Poetry` or `uv` (Recommended over `pip` for robust dependency resolution in production).

## 2. AI Models (Generative & Embeddings)
*   **Provider:** Google AI Studio (Free Tier)
*   **LLM (Generation):** `gemini-2.0-flash` or `gemini-1.5-flash` 
    *   *Why:* Offers a massive context window (great for referencing multiple papers) and a generous free tier (15 requests per minute).
*   **Embedding Model:** `text-embedding-004` (Gemini)
    *   *Why:* High-quality semantic representations with high free-tier limits.

## 3. Data Ingestion & Parsing
*   **PDF Parser:** `PyMuPDF` (also known as `fitz`) or `LlamaParse` (Free tier).
    *   *Why:* Academic papers have complex layouts (two columns, tables, footnotes). Standard parsers fail here. PyMuPDF is incredibly fast, while LlamaParse is specifically built for complex documents.
*   **Data Sourcing:** `requests` and `BeautifulSoup4` for querying the OSF (PsyArXiv) API to automate downloading papers and metadata.

## 4. Vector Database & Storage
*   **Database:** Qdrant Cloud (Free Tier)
    *   *Why:* Offers a 1GB free cluster (enough for thousands of papers). It has a fantastic Python client (`qdrant-client`) and natively supports Hybrid Search (combining vector search with keyword/BM25 search—crucial for exact academic terms).

## 5. RAG Orchestration
*   **Framework:** `LlamaIndex` (Python)
    *   *Why:* While LangChain is popular, LlamaIndex is explicitly designed for connecting custom data sources to LLMs. It has superior built-in tools for hierarchical chunking, metadata filtering, and advanced retrieval (like sentence-window retrieval), which are perfect for academic papers.

## 6. Backend & API
*   **Framework:** `FastAPI`
    *   *Why:* The industry standard for Python APIs. It is asynchronous, incredibly fast, and auto-generates Swagger documentation. You will use this to expose your RAG pipeline as a REST API.

## 7. Frontend (Python-Only)
*   **Framework:** `Streamlit` or `Chainlit`
    *   *Why:* Since you prefer Python, these frameworks allow you to build beautiful, ChatGPT-like chat interfaces using purely Python. Chainlit specifically is designed for conversational AI and handles streaming responses natively.

## 8. Deployment & CI/CD
*   **Containerization:** `Docker`
    *   *Why:* Package your FastAPI backend and all dependencies into a single container so it runs flawlessly anywhere.
*   **Backend Hosting:** Google Cloud Run (Free Tier) or Render (Free Tier).
    *   *Why:* Cloud Run gives you 2 million free requests per month and scales to zero when not in use.
*   **Frontend Hosting:** Streamlit Community Cloud or Hugging Face Spaces.
    *   *Why:* Completely free and integrates directly with your GitHub repository for automatic updates.