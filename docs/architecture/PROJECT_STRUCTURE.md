# HealthBizHub Chatbot - Project Structure

## 📁 Clean Project Organization

```
HealthBizHub_Bot/
│
├── 📄 Core Files
│   ├── run.py                           # Main entry point to run chatbot
│   ├── build_complete_kb.py             # Build knowledge base from API
│   ├── requirements.txt                 # Python dependencies
│   └── setup.sh                         # Quick setup script
│
├── 📚 Documentation
│   ├── README.md                        # Project overview
│   ├── QUICKSTART.md                    # Quick start guide
│   ├── ARCHITECTURE.md                  # System architecture
│   └── API_INTEGRATION_GUIDE.md         # API integration details
│
├── ⚙️ Configuration
│   ├── .env                            # Environment variables (API keys)
│   ├── .env.example                    # Example environment file
│   └── config/
│       └── config.yaml                 # Main configuration file
│
├── 🗄️ Data
│   └── data/
│       ├── documents/                  # Source documents (empty, using API)
│       └── vector_db/                  # ChromaDB vector database
│           ├── chroma.sqlite3
│           └── [embeddings data]
│
├── 🧠 Source Code
│   └── src/
│       ├── __init__.py
│       ├── main.py                     # CLI entry point
│       ├── chatbot.py                  # Main chatbot orchestrator
│       │
│       ├── agents/                     # Agentic workflow
│       │   ├── __init__.py
│       │   ├── base_agent.py          # Main agent with tools
│       │   ├── grader_agent.py        # Document relevance grading
│       │   ├── state.py               # Workflow state management
│       │   └── workflow.py            # LangGraph orchestration
│       │
│       ├── chains/                     # LangChain chains
│       │   ├── __init__.py
│       │   ├── rag_chain.py           # Answer generation
│       │   └── rewrite_chain.py       # Query improvement
│       │
│       ├── embeddings/                 # Embedding management
│       │   ├── __init__.py
│       │   └── embedding_manager.py   # HuggingFace embeddings
│       │
│       ├── retrievers/                 # Data retrieval
│       │   ├── __init__.py
│       │   ├── api_url_fetcher.py     # Fetch URLs from API
│       │   ├── api_loader.py          # Web crawler (crawl4ai)
│       │   └── vector_retriever.py    # Vector DB operations
│       │
│       └── utils/                      # Utilities
│           ├── __init__.py
│           ├── config.py              # Config loader
│           └── logger.py              # Logging setup
│
├── 🧪 Tests
│   └── tests/                         # Unit tests (future)
│
└── 🛠️ Utilities
    └── utilities/
        ├── web_crawler.py             # crawl4ai crawler
        └── call_llm.py                # LLM utilities
```

## 🎯 Key Scripts

### 1. Build Knowledge Base
```bash
python build_complete_kb.py
```
- Fetches 1,064 URLs from HealthBizHub API
- Crawls all pages with depth control
- Generates HuggingFace embeddings (FREE)
- Stores in ChromaDB vector database
- Tests system with sample queries

### 2. Run Chatbot
```bash
python run.py
```
- Interactive CLI chatbot
- Agentic RAG workflow
- Document relevance grading
- Query rewriting
- Context-aware responses

### 3. Alternative Entry Point
```bash
python -m src.main
```
- Direct module execution
- Same functionality as run.py

## 📊 System Statistics

### Knowledge Base (Built on Nov 5, 2025)
- **URLs Crawled**: 1,075
  - 1,064 from API (148 users_data + 916 data_posts)
  - 11 from config.yaml
- **Document Chunks**: 9,166
  - Chunk size: 500 characters
  - Overlap: 50 characters
- **Embeddings**: HuggingFace sentence-transformers/all-MiniLM-L6-v2
  - Dimension: 384
  - Cost: FREE (no API charges)
- **Vector Database**: ChromaDB
  - Location: `./data/vector_db/`
- **Build Time**: 32 minutes 56 seconds

### Technology Stack
- **Framework**: LangChain 0.3.1
- **Orchestration**: LangGraph 0.2.28
- **Vector DB**: ChromaDB 0.5.5
- **LLM**: OpenAI GPT-4o-mini
- **Embeddings**: HuggingFace sentence-transformers
- **Crawler**: crawl4ai
- **Language**: Python 3.12

## 🔧 Configuration Highlights

### API Integration
- **Endpoint**: `https://www.healthbizhub.com/api/widget/get/json/users_filename_api`
- **Include Posts**: `true` (enables data_posts section)
- **Max Depth**: `1` (crawl API URLs + their links)
- **Max Pages**: `1500` (accommodates full dataset)

### Embedding Settings
- **Provider**: `huggingface`
- **Model**: `sentence-transformers/all-MiniLM-L6-v2`
- **Chunk Size**: `500`
- **Chunk Overlap**: `50`

### LLM Settings
- **Model**: `gpt-4o-mini`
- **Temperature**: `0.0` (deterministic)

## 🚀 Quick Start

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your OPENAI_API_KEY
   ```

3. **Build knowledge base** (one-time):
   ```bash
   python build_complete_kb.py
   ```

4. **Run chatbot**:
   ```bash
   python run.py
   ```

## 📝 Notes

- The system is **fully modular** and production-ready
- All 1,064 URLs from HealthBizHub are indexed
- Uses **FREE HuggingFace embeddings** (no embedding API costs)
- Agentic workflow with **document grading** and **query rewriting**
- **Depth tracking** prevents infinite crawling
- **Progress logging** every 10 pages during build

## 🎓 Features

### Agentic RAG Workflow
1. **Retrieval**: Fetch relevant documents from vector DB
2. **Grading**: Evaluate document relevance
3. **Decision**: Use docs or rewrite query
4. **Generation**: Create context-aware response
5. **Recursion Control**: Limit to 10 iterations

### Advanced Capabilities
- ✅ Semantic search with HuggingFace embeddings
- ✅ Document relevance scoring
- ✅ Query rewriting for better results
- ✅ Context-aware answer generation
- ✅ Comprehensive logging
- ✅ Progress tracking during build
- ✅ Automatic testing

## 📧 Support

For questions or issues, refer to:
- `README.md` - General overview
- `QUICKSTART.md` - Getting started
- `ARCHITECTURE.md` - Technical details
- `API_INTEGRATION_GUIDE.md` - API documentation
