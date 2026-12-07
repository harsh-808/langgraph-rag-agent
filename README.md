# LangGraph RAG Agent

An intelligent document-based AI assistant built using **LangGraph, LangChain, Groq, ChromaDB, FastAPI, and Streamlit**. The application combines Retrieval-Augmented Generation (RAG) with web search to answer user queries using uploaded documents and external information.

## Overview

This project implements a LangGraph-based AI agent that intelligently routes user queries to different processing paths:

- **RAG-based retrieval:** Retrieves relevant information from uploaded PDF documents using ChromaDB.
- **Web search:** Uses Tavily to retrieve external information when required.
- **Direct responses:** Handles general questions and conversational queries.
- **Retrieval evaluation:** Uses an LLM-based judge to evaluate whether retrieved document context is sufficient to answer a query.

The application provides an interactive Streamlit interface connected to a FastAPI backend.

## Key Features

- PDF document upload and text extraction.
- Document chunking and embedding generation.
- Semantic search using ChromaDB.
- Intelligent query routing using LangGraph.
- LLM-based evaluation of retrieved context.
- Optional web search through Tavily.
- Session-based conversation memory using LangGraph's MemorySaver.
- Execution trace events to observe the agent's workflow.
- Interactive Streamlit frontend.

## Tech Stack

| Category | Technologies |
|---|---|
| Language | Python |
| Agent Framework | LangGraph |
| LLM Framework | LangChain |
| LLM Provider | Groq |
| Language Model | GPT-OSS-20B |
| Vector Database | ChromaDB |
| Embeddings | HuggingFace Sentence Transformers |
| Web Search | Tavily |
| Backend | FastAPI |
| Frontend | Streamlit |
| Document Processing | PyPDFLoader |
| Environment Management | uv |

## Architecture

The application follows a graph-based agent workflow implemented using LangGraph.

### Agent Workflow

1. **Router:** Analyzes the user query and determines whether to use document retrieval, web search, or a direct response.
2. **RAG Lookup:** Retrieves relevant document chunks from ChromaDB.
3. **RAG Evaluation:** An LLM-based judge evaluates whether the retrieved context is sufficient.
4. **Web Search:** If document context is insufficient and web search is enabled, the agent retrieves external information through Tavily.
5. **Answer Generation:** Generates a response using the available context.

### Workflow Diagram

```text
             User Query
                  |
                  v
             Query Router
                  |
        +---------+---------+
        |         |         |
        v         v         v
       RAG       Web      Direct
     Retrieval  Search    Answer
        |
        v
   RAG Evaluation
        |
   +----+----+
   |         |
Sufficient  Insufficient
   |         |
   v         v
 Answer   Web Search
             |
             v
       Answer Generation
             |
             v
        Final Response
```

*The actual graph uses conditional routing; the diagram is a simplified representation.*

## Project Structure

```text
agentbot/
│
├── backend/
│   ├── agent.py
│   ├── config.py
│   ├── main.py
│   └── vectorstore.py
│
├── frontend/
│   ├── app.py
│   ├── backend_api.py
│   ├── config.py
│   ├── session_manager.py
│   ├── ui_components.py
│   └── style.css
│
├── .env.example
├── .gitignore
├── pyproject.toml
├── requirements.txt
└── uv.lock
```

## Installation and Setup

### Prerequisites

- Python 3.14 or compatible project environment
- Git
- uv package manager
- Groq API key
- Tavily API key

### 1. Clone the Repository

```bash
git clone https://github.com/harsh-808/langgraph-rag-agent.git
cd langgraph-rag-agent
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root and add:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
DOC_SOURCE_DIR=data

FASTAPI_BASE_URL=http://127.0.0.1:8000
```

Replace the placeholder values with your API keys.

### 4. Start the Backend

Open a terminal:

```bash
cd backend
uv run uvicorn main:app --reload
```

The FastAPI backend runs at:

`http://127.0.0.1:8000`

### 5. Start the Frontend

Open a second terminal from the project root:

```bash
uv run streamlit run frontend/app.py
```

The Streamlit interface is available at:

`http://localhost:8501`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks backend health |
| POST | `/upload-document/` | Uploads and indexes a PDF |
| POST | `/chat/` | Sends a query to the LangGraph agent |

## Vector Database and Retrieval

The project uses ChromaDB as its local vector database.

- **Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`
- **Chunk Size:** 1000 characters
- **Chunk Overlap:** 200 characters
- **Retrieval:** Top 5 relevant chunks

Uploaded PDF content is extracted, split into smaller chunks, converted into embeddings, and stored in ChromaDB for semantic retrieval.

## Future Improvements

- Support for additional document formats.
- Improved retrieval accuracy and evaluation.
- More advanced agent workflows.
- Enhanced conversation history management.
- Deployment and production monitoring.

## Author

**Harshvardhan Pillay**

- GitHub: [@harsh-808](https://github.com/harsh-808)
- LinkedIn: https://www.linkedin.com/in/harshvardhan-pillay/

---

*Built as a hands-on project to explore AI agents, Retrieval-Augmented Generation, vector databases, and LLM-powered application development.*
