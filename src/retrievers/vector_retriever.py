"""Vector retriever for document retrieval."""

import logging
import re
from pathlib import Path
from typing import List, Optional

from langchain_community.document_loaders import WebBaseLoader
from langchain_community.vectorstores import Chroma
from langchain_community.vectorstores.utils import filter_complex_metadata
from langchain_core.documents import Document
from langchain_core.tools import Tool

from src.embeddings.embedding_manager import EmbeddingManager
from src.retrievers.api_loader import HealthBizHubAPILoader
# from src.retrievers.hybrid_retriever import HybridRetriever  # Disabled for now
from src.utils.config import Config
from src.utils.logger import setup_logger


class VectorRetriever:
    """Manages vector store and document retrieval."""
    
    def __init__(self, config: Config, embedding_manager: EmbeddingManager):
        """
        Initialize the vector retriever.
        
        Args:
            config: Configuration object
            embedding_manager: Embedding manager instance
        """
        self.config = config
        self.embedding_manager = embedding_manager
        self.logger = setup_logger(__name__)
        
        self.vector_store = None
        self.retriever = None
        self.retriever_tool = None
        self.hybrid_retriever = None
        self.all_documents = []  # Store all docs for hybrid retriever
    
    def load_documents_from_urls(
        self, 
        urls: List[str],
        use_api_loader: bool = True,
        follow_links: bool = False
    ) -> List[Document]:
        """
        Load documents from URLs.
        
        Args:
            urls: List of URLs to load
            use_api_loader: Use HealthBizHubAPILoader (with crawl4ai) instead of WebBaseLoader
            follow_links: Whether to follow links and crawl discovered pages
            
        Returns:
            List of loaded documents
        """
        if use_api_loader:
            return self._load_with_api_loader(urls, follow_links)
        else:
            return self._load_with_webloader(urls)
    
    def _load_with_api_loader(
        self, 
        urls: List[str],
        follow_links: bool = False
    ) -> List[Document]:
        """
        Load documents using HealthBizHubAPILoader (with crawl4ai).
        
        Args:
            urls: List of URLs to load
            follow_links: Whether to follow links
            
        Returns:
            List of loaded documents
        """
        self.logger.info(f"Loading documents using API loader from {len(urls)} URLs")
        
        try:
            api_loader = HealthBizHubAPILoader()
            documents = api_loader.load_all_pages(
                urls=urls,
                follow_links=follow_links,
                max_pages=self.config.get("crawler.max_pages", 100),
                max_depth=self.config.get("crawler.max_depth", 1)
            )
            
            self.logger.info(f"Successfully loaded {len(documents)} documents")
            return documents
            
        except Exception as e:
            self.logger.error(f"API loader failed: {e}")
            self.logger.info("Falling back to WebBaseLoader")
            return self._load_with_webloader(urls)
    
    def _load_with_webloader(self, urls: List[str]) -> List[Document]:
        """
        Load documents using basic WebBaseLoader (fallback).
        
        Args:
            urls: List of URLs to load
            
        Returns:
            List of loaded documents
        """
        self.logger.info(f"Loading documents from {len(urls)} URLs")
        documents = []
        
        for url in urls:
            try:
                loader = WebBaseLoader(url)
                docs = loader.load()
                documents.extend(docs)
                self.logger.debug(f"Loaded {len(docs)} documents from {url}")
            except Exception as e:
                self.logger.error(f"Error loading {url}: {e}")
        
        self.logger.info(f"Successfully loaded {len(documents)} documents")
        return documents
    
    def create_vector_store(
        self,
        documents: Optional[List[Document]] = None,
        urls: Optional[List[str]] = None,
        persist: bool = True
    ):
        """
        Create or load vector store.
        
        Args:
            documents: Pre-loaded documents (optional)
            urls: URLs to load documents from (optional)
            persist: Whether to persist the vector store
        """
        # Load documents if not provided
        if documents is None:
            if urls is None:
                urls = self.config.data_urls
            documents = self.load_documents_from_urls(urls)
        
        # Split documents
        split_docs = self.embedding_manager.split_documents(documents)
        
        # Filter complex metadata (lists, dicts) that ChromaDB doesn't support
        self.logger.info("Filtering complex metadata from documents")
        split_docs = filter_complex_metadata(split_docs)
        
        # Store documents for hybrid retriever
        self.all_documents = split_docs
        
        # Create vector store
        persist_dir = self.config.vector_store_path if persist else None
        
        self.logger.info(f"Creating vector store with {len(split_docs)} document chunks")
        
        self.vector_store = Chroma.from_documents(
            documents=split_docs,
            embedding=self.embedding_manager.get_embeddings(),
            persist_directory=persist_dir,
            collection_name=self.config.get("vector_store.collection_name", "healthbizhub_docs")
        )
        
        self.logger.info("Vector store created successfully")
        
        # Initialize hybrid retriever if enabled
        if self.config.get("hybrid_retriever.enable", False):
            self.initialize_hybrid_retriever()
        
        return self.vector_store
    
    def load_existing_vector_store(self):
        """Load existing vector store from disk."""
        persist_dir = self.config.vector_store_path
        
        if not Path(persist_dir).exists():
            raise FileNotFoundError(
                f"Vector store not found at {persist_dir}. "
                f"Please create it first using create_vector_store()"
            )
        
        self.logger.info(f"Loading vector store from {persist_dir}")
        
        self.vector_store = Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embedding_manager.get_embeddings(),
            collection_name=self.config.get("vector_store.collection_name", "healthbizhub_docs")
        )
        
        self.logger.info("Vector store loaded successfully")
        return self.vector_store
    
    def get_retriever(self, **kwargs):
        """
        Get retriever from vector store.
        
        Args:
            **kwargs: Additional retriever arguments
            
        Returns:
            Retriever instance
        """
        if self.vector_store is None:
            raise ValueError("Vector store not initialized. Call create_vector_store() or load_existing_vector_store() first.")
        
        search_kwargs = {
            "k": self.config.retriever_k,
            **kwargs
        }
        
        self.retriever = self.vector_store.as_retriever(
            search_type=self.config.get("retriever.search_type", "similarity"),
            search_kwargs=search_kwargs
        )
        
        return self.retriever
    
    def get_dynamic_k_value(self, query_complexity: str = "simple") -> int:
        """
        Get dynamic k value based on query complexity.
        
        Args:
            query_complexity: Query complexity level (simple, specific, comprehensive)
            
        Returns:
            Number of documents to retrieve
        """
        if not self.config.enable_dynamic_k:
            return self.config.retriever_k
        
        complexity_map = {
            "simple": self.config.retriever_k_simple,
            "specific": self.config.retriever_k_specific,
            "comprehensive": self.config.retriever_k_comprehensive
        }
        
        k_value = complexity_map.get(query_complexity, self.config.retriever_k)
        self.logger.info(f"Using dynamic k={k_value} for {query_complexity} query")
        return k_value
    
    def create_retriever_tool(self, name: str = "retriever_vector_db", description: str = None):
        """
        Create a retriever tool for agent use with dynamic k support.
        
        Args:
            name: Tool name
            description: Tool description
            
        Returns:
            Retriever tool
        """
        if self.retriever is None:
            self.get_retriever()
        
        if description is None:
            description = "Search and retrieve information about HealthBizHub"
        
        # Create a custom retriever tool that supports dynamic k
        from langchain_core.tools import Tool
        
        def dynamic_retriever_func(query: str) -> str:
            """Retriever function with dynamic k based on query complexity."""
            # Get query complexity from workflow state if available
            # For now, analyze it directly from the query
            complexity = self._analyze_query_for_retrieval(query)
            k_value = self.get_dynamic_k_value(complexity)
            
            # Create a temporary retriever with dynamic k
            temp_retriever = self.vector_store.as_retriever(
                search_type=self.config.get("retriever.search_type", "similarity"),
                search_kwargs={"k": k_value}
            )
            
            # Retrieve documents
            docs = temp_retriever.invoke(query)
            
            # Format documents for LLM
            return "\n\n".join([doc.page_content for doc in docs])
        
        self.retriever_tool = Tool(
            name=name,
            description=description,
            func=dynamic_retriever_func
        )
        
        self.logger.info(f"Created dynamic retriever tool: {name}")
        return self.retriever_tool
    
    def _analyze_query_for_retrieval(self, query: str) -> str:
        """
        Quick query analysis for retrieval (simplified version).
        
        Args:
            query: User query
            
        Returns:
            Query complexity level
        """
        import re
        query_lower = query.lower()
        
        # Check for comprehensive patterns
        if any(pattern in query_lower for pattern in [
            'all areas', 'all details', 'everything about', 'complete list',
            'compare', 'comprehensive', 'list all', 'how many'
        ]):
            return "comprehensive"
        
        # Check for specific patterns
        if any(pattern in query_lower for pattern in [
            'tell me about', 'details about', 'information about',
            'what does', 'services offered', 'products offered'
        ]) or re.search(r'\b(inbody|bioscan|vimergy|healthbizhub)\b', query_lower):
            return "specific"
        
        return "simple"
    
    def initialize_hybrid_retriever(self):
        """Initialize hybrid retriever (semantic + keyword search)."""
        if not self.vector_store:
            raise ValueError("Vector store must be initialized first")
        
        if not self.all_documents:
            self.logger.warning("No documents available for hybrid retriever")
            return
        
        semantic_weight = self.config.get("hybrid_retriever.semantic_weight", 0.7)
        keyword_weight = self.config.get("hybrid_retriever.keyword_weight", 0.3)
        
        self.logger.info("Hybrid retriever disabled - EnsembleRetriever not available")
        self.hybrid_retriever = None
        # self.hybrid_retriever = HybridRetriever(
        #     vector_store=self.vector_store,
        #     documents=self.all_documents,
        #     config=self.config,
        #     semantic_weight=semantic_weight,
        #     keyword_weight=keyword_weight
        # )
        # self.logger.info("Hybrid retriever initialized successfully")
    
    def get_hybrid_relevant_documents(
        self,
        query: str,
        k: int = 10,
        query_depth: str = "general"
    ) -> List[Document]:
        """
        Retrieve documents using hybrid search.
        
        Args:
            query: User's query
            k: Number of documents to retrieve
            query_depth: Depth level for weight adjustment
            
        Returns:
            List of relevant documents
        """
        if not self.hybrid_retriever:
            self.logger.warning("Hybrid retriever not initialized, using semantic only")
            return self.retriever.invoke(query)[:k]
        
        return self.hybrid_retriever.get_relevant_documents(
            query=query,
            k=k,
            query_type=query_depth
        )
