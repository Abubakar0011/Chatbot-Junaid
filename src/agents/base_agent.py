"""Base agent for the RAG system."""

import logging
import re
from typing import Dict, List, Literal

from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq

from src.utils.config import Config
from src.utils.logger import setup_logger


class BaseAgent:
    """Base agent that handles LLM interactions."""
    
    def __init__(self, config: Config, tools: List = None):
        """
        Initialize the base agent.
        
        Args:
            config: Configuration object
            tools: List of tools available to the agent
        """
        self.config = config
        self.tools = tools or []
        self.logger = setup_logger(__name__)
        
        # Initialize LLM
        self.llm = self._initialize_llm()
        
        # Bind tools to LLM if available
        if self.tools:
            self.llm = self.llm.bind_tools(self.tools)
        
        self.logger.info(f"Initialized BaseAgent with model: {config.llm_model}")
    
    def _initialize_llm(self):
        """Initialize the language model."""
        try:
            # Use OpenAI by default
            llm = ChatOpenAI(
                model=self.config.llm_model,
                temperature=self.config.llm_temperature,
                openai_api_key=self.config.openai_api_key
            )
            return llm
        except Exception as e:
            self.logger.error(f"Error initializing LLM: {e}")
            raise
    
    def analyze_query_complexity(self, query: str) -> Literal["simple", "specific", "comprehensive"]:
        """
        Analyze query complexity to determine optimal retrieval k value.
        
        Args:
            query: User's question
            
        Returns:
            Query complexity level: simple, specific, or comprehensive
        """
        query_lower = query.lower()
        
        # Comprehensive query patterns (need lots of documents)
        comprehensive_patterns = [
            r'\ball\b.*\bareas?\b',
            r'\bevery\b.*\b(area|service|product|feature)s?\b',
            r'\bcomplete\b.*\b(list|details?|information)\b',
            r'\bcompare\b',
            r'\bcomparison\b',
            r'\ball\b.*\bdetails?\b',
            r'\beverything\b.*\babout\b',
            r'\bcomprehensive\b',
            r'\btell me about all\b',
            r'\blist all\b',
            r'\bwhat are all\b',
            r'\bhow many\b.*\b(areas?|services?|products?)\b'
        ]
        
        # Specific business/detailed query patterns (need moderate documents)
        specific_patterns = [
            r'\btell me (about|more about)\b.*\b(inbody|bioscan|vimergy|specific company name)\b',
            r'\bwhat (does|is)\b.*\b(company|business)\b.*\boffer\b',
            r'\bdetails? (about|on|regarding)\b',
            r'\binformation (about|on)\b',
            r'\bservices? (offered|provided|available)\b',
            r'\bproducts? (offered|provided|available)\b',
            r'\b(inbody|bioscan|vimergy|healthbizhub)\b.*\b(services?|products?|features?|areas?)\b',
            r'\bwhat can\b.*\b(provide|offer|do)\b',
            r'\btell me about\b(?!.*\ball\b)',
            r'\bexplain\b.*\b(services?|products?|business)\b'
        ]
        
        # Check for comprehensive patterns first
        for pattern in comprehensive_patterns:
            if re.search(pattern, query_lower):
                self.logger.info(f"Query classified as COMPREHENSIVE (k={self.config.retriever_k_comprehensive})")
                return "comprehensive"
        
        # Check for specific patterns
        for pattern in specific_patterns:
            if re.search(pattern, query_lower):
                self.logger.info(f"Query classified as SPECIFIC (k={self.config.retriever_k_specific})")
                return "specific"
        
        # Additional heuristics
        word_count = len(query.split())
        has_company_names = bool(re.search(r'\b(inbody|bioscan|vimergy|healthbizhub)\b', query_lower))
        
        # Long queries with company names are likely specific
        if word_count > 8 and has_company_names:
            self.logger.info(f"Query classified as SPECIFIC (k={self.config.retriever_k_specific})")
            return "specific"
        
        # Default to simple
        self.logger.info(f"Query classified as SIMPLE (k={self.config.retriever_k_simple})")
        return "simple"
    
    def invoke(self, state: Dict) -> Dict:
        """
        Invoke the agent with the current state.
        
        Args:
            state: Current agent state containing messages
            
        Returns:
            Updated state with agent response
        """
        print("---Agent Call---")
        self.logger.debug("Agent invoked")
        
        messages = state["messages"]
        
        # Analyze query complexity if dynamic k is enabled
        if self.config.enable_dynamic_k and messages:
            query = messages[0].content if hasattr(messages[0], 'content') else str(messages[0])
            complexity = self.analyze_query_complexity(query)
            # Store complexity in state for retriever to use
            state["query_complexity"] = complexity
        
        # Get response from LLM
        response = self.llm.invoke(messages)
        
        return {"messages": [response]}
