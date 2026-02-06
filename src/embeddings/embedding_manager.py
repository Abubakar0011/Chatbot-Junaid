"""Embedding manager for document embeddings."""

import logging
import os
from typing import List

from langchain_openai import OpenAIEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from src.utils.config import Config
from src.utils.logger import setup_logger


class EmbeddingManager:
    """Manages document embeddings and text splitting."""
    
    def __init__(self, config: Config):
        """
        Initialize the embedding manager.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.logger = setup_logger(__name__)
        
        # Force HuggingFace to use local cache only (avoid network calls)
        os.environ['HF_HUB_OFFLINE'] = '1'
        os.environ['TRANSFORMERS_OFFLINE'] = '1'
        os.environ['HF_DATASETS_OFFLINE'] = '1'
        
        # Initialize embeddings based on provider
        embeddings_provider = config.get("embeddings.provider", "huggingface").lower()
        
        if embeddings_provider == "huggingface":
            model_name = config.get("embeddings.model", "sentence-transformers/all-MiniLM-L6-v2")
            self.embeddings = HuggingFaceEmbeddings(
                model_name=model_name,
                model_kwargs={'device': 'cpu', 'local_files_only': True},
                encode_kwargs={'normalize_embeddings': True}
            )
            self.logger.info(f"Using HuggingFace embeddings (offline mode): {model_name}")
        else:
            # Fallback to OpenAI
            self.embeddings = OpenAIEmbeddings(
                model=config.get("embeddings.model", "text-embedding-ada-002"),
                openai_api_key=config.openai_api_key
            )
            self.logger.info(f"Using OpenAI embeddings")
        
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            length_function=len,
            add_start_index=True,
        )
        
        self.logger.info(
            f"Initialized EmbeddingManager with chunk_size={config.chunk_size}, "
            f"chunk_overlap={config.chunk_overlap}"
        )
    
    def split_documents(self, documents: List[Document]) -> List[Document]:
        """
        Split documents into chunks.
        
        Args:
            documents: List of documents to split
            
        Returns:
            List of split document chunks
        """
        self.logger.info(f"Splitting {len(documents)} documents")
        split_docs = self.text_splitter.split_documents(documents)
        self.logger.info(f"Created {len(split_docs)} document chunks")
        return split_docs
    
    def get_embeddings(self):
        """
        Get the embeddings model.
        
        Returns:
            OpenAI embeddings model
        """
        return self.embeddings
