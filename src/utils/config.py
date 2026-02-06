"""Configuration management for the HealthBizHub RAG Chatbot."""

import os
from pathlib import Path
from typing import Any, Dict, List

import yaml
from dotenv import load_dotenv


class Config:
    """Configuration manager for the RAG chatbot."""
    
    def __init__(self, config_path: str = None):
        """
        Initialize configuration.
        
        Args:
            config_path: Path to the config YAML file
        """
        # Load environment variables
        load_dotenv()
        
        # Set default config path
        if config_path is None:
            base_dir = Path(__file__).parent.parent.parent
            config_path = base_dir / "config" / "config.yaml"
        
        self.config_path = config_path
        self.config = self._load_config()
        self._validate_env_vars()
    
    def _load_config(self) -> Dict[str, Any]:
        """Load configuration from YAML file."""
        try:
            with open(self.config_path, 'r') as f:
                return yaml.safe_load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Config file not found: {self.config_path}")
        except yaml.YAMLError as e:
            raise ValueError(f"Error parsing config file: {e}")
    
    def _validate_env_vars(self):
        """Validate required environment variables."""
        required_vars = ["OPENAI_API_KEY"]
        missing_vars = [var for var in required_vars if not os.getenv(var)]
        
        if missing_vars:
            raise ValueError(
                f"Missing required environment variables: {', '.join(missing_vars)}\n"
                f"Please set them in your .env file or environment."
            )
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by key.
        
        Args:
            key: Configuration key (supports nested keys with dots, e.g., 'llm.model')
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default
        
        return value
    
    @property
    def openai_api_key(self) -> str:
        """Get OpenAI API key."""
        return os.getenv("OPENAI_API_KEY")
    
    @property
    def groq_api_key(self) -> str:
        """Get Groq API key."""
        return os.getenv("GROQ_API_KEY")
    
    @property
    def langchain_api_key(self) -> str:
        """Get LangChain API key."""
        return os.getenv("LANGCHAIN_API_KEY")
    
    @property
    def llm_model(self) -> str:
        """Get LLM model name."""
        return self.get("llm.model", "gpt-4o-mini")
    
    @property
    def llm_temperature(self) -> float:
        """Get LLM temperature."""
        return self.get("llm.temperature", 0.0)
    
    @property
    def chunk_size(self) -> int:
        """Get text chunk size."""
        return self.get("embeddings.chunk_size", 500)
    
    @property
    def chunk_overlap(self) -> int:
        """Get text chunk overlap."""
        return self.get("embeddings.chunk_overlap", 50)
    
    @property
    def data_urls(self) -> List[str]:
        """Get list of URLs to scrape."""
        return self.get("data_sources.urls", [])
    
    @property
    def vector_store_path(self) -> str:
        """Get vector store persist directory."""
        return self.get("vector_store.persist_directory", "./data/vector_db")
    
    @property
    def retriever_k(self) -> int:
        """Get number of documents to retrieve."""
        return self.get("retriever.k", 4)
    
    @property
    def retriever_k_simple(self) -> int:
        """Get k for simple queries."""
        return self.get("retriever.k_simple", 4)
    
    @property
    def retriever_k_specific(self) -> int:
        """Get k for specific queries."""
        return self.get("retriever.k_specific", 15)
    
    @property
    def retriever_k_comprehensive(self) -> int:
        """Get k for comprehensive queries."""
        return self.get("retriever.k_comprehensive", 20)
    
    @property
    def enable_dynamic_k(self) -> bool:
        """Check if dynamic k is enabled."""
        return self.get("retriever.enable_dynamic_k", True)
    
    @property
    def verbose(self) -> bool:
        """Get verbose mode setting."""
        return self.get("agent.verbose", True)
