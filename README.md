<div align="center">

# 🔬 AI Research Assistant

**Multi-agent AI research tool that searches the web, reads articles, and synthesizes comprehensive reports with citations.**

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688.svg)](https://fastapi.tiangolo.com)
[![LangGraph](https://img.shields.io/badge/LangGraph-0.2+-orange.svg)](https://github.com/langchain-ai/langgraph)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.38+-FF4B4B.svg)](https://streamlit.io)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)

[Features](#-features) · [Architecture](#-architecture) · [Quick Start](#-quick-start) · [API Reference](#-api-reference) · [Configuration](#%EF%B8%8F-configuration)

</div>

---

## 📋 Overview

AI Research Assistant is a production-ready, multi-agent research pipeline that automates the process of web research. Given a research question, it:

1. **Plans** — Decomposes the query into focused sub-queries using an LLM strategist
2. **Searches** — Executes web searches via DuckDuckGo (free, no API key) or Tavily
3. **Scrapes** — Fetches and cleans full article content with BeautifulSoup
4. **Indexes** — Stores content in a ChromaDB vector store for RAG retrieval
5. **Analyzes** — Identifies gaps and generates follow-up queries for multi-hop research
6. **Synthesizes** — Produces a comprehensive report with inline citations

The entire pipeline is orchestrated by **LangGraph**, powered by **Groq** (free LLM inference), traced by **LangSmith**, served via **FastAPI**, and presented through a **Streamlit** UI. Uses **HuggingFace sentence-transformers** for fully local, free embeddings.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Multi-Hop Research** | Iterative search → scrape → analyze cycles that dig deeper into topics |
| **Configurable Depth** | Quick (3 queries), Moderate (5 queries, 2 hops), Comprehensive (8+ queries, 3 hops) |
| **RAG-Enhanced Synthesis** | ChromaDB vector store indexes scraped content for precise context retrieval |
| **PDF Export** | Professional PDF reports with title pages, sections, and formatted citations |
| **Streaming Status** | Real-time progress tracking through the Streamlit UI |
| **LangSmith Tracing** | Full observability into every LLM call, tool invocation, and agent decision |
| **Async Pipeline** | Non-blocking research execution with background task management |
| **Docker Ready** | Multi-service Docker Compose setup for one-command deployment |

---

## 🏗 Architecture

```
┌──────────────────────────────────────────────────────────┐
│                   Streamlit Frontend                      │
│        (Query Input · Progress · Report Viewer)          │
└────────────────────────┬─────────────────────────────────┘
                         │ REST API
┌────────────────────────▼─────────────────────────────────┐
│                   FastAPI Backend                          │
│           (Task Management · PDF Export)                  │
└────────────────────────┬─────────────────────────────────┘
                         │
┌────────────────────────▼─────────────────────────────────┐
│              LangGraph Orchestration                       │
│                                                           │
│   PLAN ──▶ SEARCH ──▶ SCRAPE ──▶ RAG ──▶ ANALYZE        │
│              ▲                                │           │
│              └────── (more hops?) ────────────┘           │
│                                               │           │
│                                     SYNTHESIZE ──▶ END   │
└──────────┬──────────────┬────────────────┬───────────────┘
           │              │                │
     ┌─────▼─────┐ ┌─────▼─────┐  ┌──────▼───────┐
     │  Tavily/   │ │  ChromaDB │  │  LangSmith   │
     │  SerpAPI   │ │  (Vector  │  │  (Tracing)   │
     │  (Search)  │ │   Store)  │  │              │
     └───────────┘ └───────────┘  └──────────────┘
```

> For detailed architecture documentation, see [`docs/architecture.md`](docs/architecture.md)

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Groq API key (free at [console.groq.com](https://console.groq.com))
- Optional: Tavily API key, LangSmith API key, Docker

### 1. Clone & Install

```bash
git clone https://github.com/RamaNarayanaVemali/ai-research-assistant.git
cd ai-research-assistant

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
# Edit .env with your API keys
```

Required keys:
```env
GROQ_API_KEY=your_groq_api_key
# DuckDuckGo search is used by default — no key needed!
```

### 3. Run the Application

**Option A: Using Make**
```bash
make run
```

**Option B: Run services separately**
```bash
# Terminal 1 — Backend
uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2 — Frontend
streamlit run frontend/app.py --server.port 8501
```

**Option C: Using Docker**
```bash
docker-compose up --build
```

### 4. Access the Application

| Service | URL |
|---------|-----|
| Frontend | http://localhost:8501 |
| API | http://localhost:8000 |
| API Docs (Swagger) | http://localhost:8000/docs |
| API Docs (ReDoc) | http://localhost:8000/redoc |

---

## 📡 API Reference

### Start Research
```bash
curl -X POST http://localhost:8000/api/v1/research/start \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the latest advances in quantum computing?",
    "depth": "comprehensive",
    "max_hops": 3
  }'
```

### Check Status
```bash
curl http://localhost:8000/api/v1/research/status/{task_id}
```

### Get Result
```bash
curl http://localhost:8000/api/v1/research/result/{task_id}
```

### Export PDF
```bash
curl -X POST http://localhost:8000/api/v1/research/export-pdf \
  -H "Content-Type: application/json" \
  -d '{"task_id": "your-task-id"}'
```

> Full API documentation: [`docs/api-reference.md`](docs/api-reference.md) or visit `/docs` when the server is running.

---

## ⚙️ Configuration

All configuration is managed through environment variables (`.env` file):

| Variable | Default | Description |
|----------|---------|-------------|
| `GROQ_API_KEY` | — | Groq API key (free at console.groq.com) |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` | Groq LLM model name |
| `SEARCH_PROVIDER` | `duckduckgo` | Search provider (`duckduckgo` or `tavily`) |
| `TAVILY_API_KEY` | — | Tavily API key (optional, if using tavily) |
| `LANGCHAIN_TRACING_V2` | `false` | Enable LangSmith tracing |
| `LANGCHAIN_API_KEY` | — | LangSmith API key |
| `DEFAULT_RESEARCH_DEPTH` | `comprehensive` | Default depth setting |
| `MAX_HOPS` | `3` | Max search-analyze cycles |
| `MAX_SEARCH_RESULTS` | `10` | Results per search query |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | HuggingFace embedding model (local, free) |
| `CHUNK_SIZE` | `1000` | RAG chunk size (chars) |
| `CHUNK_OVERLAP` | `200` | RAG chunk overlap |

---

## 📁 Project Structure

```
ai-research-assistant/
├── src/
│   ├── agents/              # LangGraph agents
│   │   ├── graph.py         # Workflow orchestration
│   │   ├── researcher.py    # Query planner + gap analyzer
│   │   ├── scraper.py       # Web content scraper
│   │   ├── synthesizer.py   # Report generator
│   │   └── states.py        # State definitions
│   ├── tools/               # External tool integrations
│   │   ├── search.py        # Tavily/SerpAPI abstraction
│   │   └── pdf_export.py    # PDF report generation
│   ├── rag/                 # RAG pipeline
│   │   ├── embeddings.py    # Embedding configuration
│   │   ├── vectorstore.py   # ChromaDB management
│   │   └── retriever.py     # Store + retrieve node
│   ├── api/                 # FastAPI backend
│   │   ├── main.py          # App entry point
│   │   ├── routes/          # API endpoints
│   │   ├── models/          # Pydantic schemas
│   │   └── middleware/      # CORS, etc.
│   ├── config/              # Settings management
│   └── utils/               # Logging, helpers
├── frontend/                # Streamlit UI
│   ├── app.py               # Main app
│   ├── components/          # UI components
│   └── assets/              # CSS styles
├── tests/                   # Test suite
│   ├── test_agents/
│   ├── test_tools/
│   ├── test_rag/
│   └── test_api/
├── docs/                    # Documentation
│   ├── architecture.md
│   └── api-reference.md
├── scripts/                 # Dev scripts
├── docker-compose.yml
├── Dockerfile
├── Makefile
├── pyproject.toml
└── requirements.txt
```

---

## 🧪 Testing

```bash
# Run all tests
make test

# Run with coverage
make test-cov

# Run specific test module
pytest tests/test_tools/test_helpers.py -v
```

---

## 🔍 LangSmith Tracing

When `LANGCHAIN_TRACING_V2=true` and a valid `LANGCHAIN_API_KEY` is set, every agent invocation, LLM call, and tool execution is traced in LangSmith.

This enables:
- **Debugging** — inspect exact prompts and responses for each agent
- **Performance** — track latency and token usage across the pipeline
- **Evaluation** — compare report quality across different configurations

View traces at: [smith.langchain.com](https://smith.langchain.com)

---

## 🐳 Docker Deployment

```bash
# Build and start all services
docker-compose up --build -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

Services:
- `api` — FastAPI backend (port 8000)
- `frontend` — Streamlit UI (port 8501)
- `chromadb` — ChromaDB vector store (port 8100)

---

## 🛠 Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Lint
make lint

# Format
make format

# Clean up
make clean
```

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

<div align="center">
  <sub>Built with LangGraph · FastAPI · Streamlit · ChromaDB · LangSmith</sub>
</div>
