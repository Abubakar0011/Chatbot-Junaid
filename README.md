# HealthBizHub RAG Chatbot 🤖

An intelligent, agentic Retrieval-Augmented Generation (RAG) chatbot built with LangChain and LangGraph for answering questions about HealthBizHub's services, products, and resources.

## 🌟 Features

- **Agentic RAG Architecture**: Uses LangGraph for orchestrating an intelligent workflow
- **Document Relevance Grading**: Automatically assesses if retrieved documents are relevant
- **Query Rewriting**: Improves queries when initial retrieval isn't relevant
- **Vector Search**: Utilizes ChromaDB for efficient semantic search
- **Modular Design**: Clean, maintainable architecture with separated concerns
- **Multiple Interfaces**: CLI, single-query mode, and interactive chat
- **Workflow Visualization**: Generate visual representations of the agent workflow

## 📋 Architecture

```
HealthBizHub_Bot/
├── src/
│   ├── agents/              # Agent logic and workflow
│   │   ├── __init__.py
│   │   ├── state.py         # Agent state definition
│   │   ├── base_agent.py    # Main agent with tool binding
│   │   ├── grader_agent.py  # Document relevance grader
│   │   └── workflow.py      # LangGraph workflow orchestration
│   ├── chains/              # LangChain chains
│   │   ├── __init__.py
│   │   ├── rag_chain.py     # Answer generation chain
│   │   └── rewrite_chain.py # Query rewriting chain
│   ├── retrievers/          # Document retrieval
│   │   ├── __init__.py
│   │   └── vector_retriever.py  # Vector store & retriever
│   ├── embeddings/          # Embedding management
│   │   ├── __init__.py
│   │   └── embedding_manager.py
│   ├── utils/               # Utilities
│   │   ├── __init__.py
│   │   ├── config.py        # Configuration management
│   │   └── logger.py        # Logging setup
│   ├── chatbot.py           # Main chatbot class
│   └── main.py              # Entry point
├── config/
│   └── config.yaml          # Configuration settings
├── data/
│   ├── documents/           # Source documents (optional)
│   └── vector_db/           # ChromaDB storage (auto-generated)
├── .env                     # Environment variables (create from .env.example)
├── .env.example             # Example environment file
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.9 or higher
- OpenAI API key (for embeddings and LLM)
- Optional: Groq API key (alternative LLM)

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd HealthBizHub_Bot
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
cp .env.example .env
# Edit .env and add your API keys
```

Required environment variables in `.env`:
```env
OPENAI_API_KEY=your_openai_api_key_here
GROQ_API_KEY=your_groq_api_key_here  # Optional
LANGCHAIN_API_KEY=your_langchain_api_key_here  # Optional
```

### Configuration

Edit `config/config.yaml` to customize:
- LLM model and parameters
- Embedding settings
- Vector store configuration
- URLs to scrape
- Agent behavior (enable/disable grading, rewriting)

## 💬 Usage

### Interactive Chat Mode (Default)

Start an interactive chat session:

```bash
python -m src.main
```

This will:
1. Load/build the vector store index
2. Initialize the agentic RAG workflow
3. Start an interactive chat session

### Single Query Mode

Ask a single question and exit:

```bash
python -m src.main --query "What is HealthBizHub?"
```

### Rebuild Vector Store Index

Force rebuild the vector store from scratch:

```bash
python -m src.main --rebuild-index
```

### Visualize Workflow

Generate a visual representation of the agent workflow:

```bash
python -m src.main --visualize --output workflow.png
```

### Command-Line Options

```
Options:
  --config PATH         Path to config file (default: config/config.yaml)
  --rebuild-index       Rebuild vector store index from scratch
  --query TEXT          Single query mode - ask question and exit
  --visualize           Generate workflow visualization and exit
  --output PATH         Output path for visualization (default: workflow.png)
```

## 🔧 Advanced Usage

### Using as a Python Module

```python
from src.chatbot import HealthBizHubChatbot

# Initialize chatbot
chatbot = HealthBizHubChatbot()

# Setup (loads or builds vector store)
chatbot.setup(rebuild_index=False)

# Ask questions
response = chatbot.chat("What services does HealthBizHub offer?")
print(response)

# Stream responses
for update in chatbot.stream_chat("Tell me about affiliate products"):
    print(update)

# Visualize workflow
chatbot.visualize_workflow("my_workflow.png")
```

### Customizing the Workflow

Edit `src/agents/workflow.py` to customize the agent workflow:
- Add/remove nodes
- Modify conditional edges
- Add custom logic

### Adding New Data Sources

1. Edit `config/config.yaml` and add URLs to `data_sources.urls`
2. Rebuild the index: `python -m src.main --rebuild-index`

## 🏗️ How It Works

### Agentic RAG Workflow

1. **User Query**: User asks a question
2. **Agent Decision**: Agent decides whether to use retrieval tool or answer directly
3. **Retrieval**: If needed, retrieves relevant documents from vector store
4. **Grading**: Grades document relevance to the query
5. **Generation or Rewrite**:
   - If relevant: Generate answer using retrieved context
   - If not relevant: Rewrite query and retry retrieval
6. **Response**: Return final answer to user

### Key Components

- **BaseAgent**: Main agent that interacts with LLM and tools
- **GraderAgent**: Evaluates document relevance
- **RAGChain**: Generates answers from retrieved documents
- **RewriteChain**: Improves queries for better retrieval
- **VectorRetriever**: Manages document storage and retrieval
- **AgenticRAGWorkflow**: Orchestrates the entire workflow using LangGraph

## 🧪 Testing

Run the chatbot with test queries:

```bash
# Test basic functionality
python -m src.main --query "What is HealthBizHub?"

# Test with complex query
python -m src.main --query "What are the different categories of products and services available?"

# Test interactive mode
python -m src.main
```

## 📊 Monitoring & Logging

Logs are automatically generated with timestamps and log levels. To adjust logging:

1. Edit `config/config.yaml`:
```yaml
logging:
  level: "DEBUG"  # Options: DEBUG, INFO, WARNING, ERROR
```

2. Or set programmatically:
```python
from src.utils.logger import setup_logger
logger = setup_logger("my_module", level="DEBUG")
```

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

[Add your license here]

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/)
- Workflow orchestration by [LangGraph](https://langchain-ai.github.io/langgraph/)
- Vector store powered by [ChromaDB](https://www.trychroma.com/)
- LLM by [OpenAI](https://openai.com/)

## 📧 Contact

For questions or support, please contact [your contact information]

---

**Note**: Make sure to keep your API keys secure and never commit them to version control!
