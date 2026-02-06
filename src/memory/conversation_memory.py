"""Conversation memory manager for maintaining chat history and context."""

import logging
from typing import List, Dict, Literal, Optional, Tuple
from datetime import datetime

from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

from src.utils.config import Config
from src.utils.logger import setup_logger


class ConversationMemory:
    """
    Manages conversation history and provides context-aware enhancements.
    
    Features:
    - Store and retrieve chat history
    - Analyze conversation depth (general → specific)
    - Determine query type and retrieval strategy
    - Summarize long conversations
    - Provide context for query enhancement
    """
    
    def __init__(self, config: Config, max_history: int = 10):
        """
        Initialize conversation memory.
        
        Args:
            config: Configuration object
            max_history: Maximum number of message pairs to keep
        """
        self.config = config
        self.max_history = max_history
        self.logger = setup_logger(__name__)
        
        # Conversation storage
        self.history: List[BaseMessage] = []
        self.conversation_depth = 0
        self.last_topic = None
        
        # LLM for summarization (if needed)
        self.llm = ChatOpenAI(
            model=config.llm_model,
            temperature=0.0,
            openai_api_key=config.openai_api_key
        )
        
        self.logger.info(f"ConversationMemory initialized (max_history={max_history})")
    
    def add_user_message(self, message: str):
        """
        Add a user message to history.
        
        Args:
            message: User's message content
        """
        self.history.append(HumanMessage(content=message))
        self._analyze_conversation_depth(message)
        self.logger.debug(f"Added user message. Depth: {self.conversation_depth}")
    
    def add_ai_message(self, message: str):
        """
        Add an AI response to history.
        
        Args:
            message: AI's response content
        """
        self.history.append(AIMessage(content=message))
        self._manage_history_size()
        self.logger.debug(f"Added AI message. History size: {len(self.history)}")
    
    def get_history(self) -> List[BaseMessage]:
        """
        Get the full conversation history.
        
        Returns:
            List of messages
        """
        return self.history
    
    def get_formatted_history(self, include_last_n: Optional[int] = None) -> str:
        """
        Get formatted conversation history as a string.
        
        Args:
            include_last_n: Include only last N message pairs (None = all)
            
        Returns:
            Formatted history string
        """
        if not self.history:
            return "No previous conversation."
        
        # Determine how many messages to include
        if include_last_n:
            start_idx = max(0, len(self.history) - (include_last_n * 2))
            messages = self.history[start_idx:]
        else:
            messages = self.history
        
        # Format messages
        formatted = []
        for msg in messages:
            if isinstance(msg, HumanMessage):
                formatted.append(f"User: {msg.content}")
            elif isinstance(msg, AIMessage):
                formatted.append(f"Assistant: {msg.content}")
        
        return "\n".join(formatted)
    
    def get_conversation_context(self) -> str:
        """
        Get a summary of conversation context for query enhancement.
        
        Returns:
            Context summary string
        """
        if not self.history:
            return ""
        
        # If conversation is short, return full history
        if len(self.history) <= 6:  # 3 exchanges
            return self.get_formatted_history()
        
        # For longer conversations, summarize older messages
        recent_history = self.get_formatted_history(include_last_n=3)
        
        return f"Recent conversation:\n{recent_history}"
    
    def analyze_query_depth(self, query: str) -> Literal["general", "category", "specific", "deep_dive"]:
        """
        Analyze query depth level based on conversation history.
        
        Args:
            query: User's current query
            
        Returns:
            Query depth level
        """
        query_lower = query.lower()
        
        # Level 0: General/introductory questions
        general_patterns = [
            r'\bwhat is\b.*\bhealthbizhub\b',
            r'\btell me about\b.*\bhealthbizhub\b',
            r'\bwho are you\b',
            r'\bwhat do you do\b',
            r'\bintroduce\b',
            r'\bwelcome\b',
            r'\bhello\b',
            r'\bhi\b'
        ]
        
        # Level 1: Category/service level questions
        category_patterns = [
            r'\bwhat services\b',
            r'\bwhat products\b',
            r'\bwhat do you offer\b',
            r'\blist (all )?(services|products|offerings)\b',
            r'\bwhat areas\b',
            r'\bcategories\b',
            r'\btypes of\b'
        ]
        
        # Level 2: Specific service/product questions
        specific_patterns = [
            r'\btell me (more )?(about|regarding)\b.*\b(service|product|company)\b',
            r'\bdetails? (about|on|regarding)\b',
            r'\bwhat (does|is)\b.*\b(offer|provide)\b',
            r'\b(inbody|bioscan|vimergy|ai|digital marketing|legal|financial)\b',
            r'\bwhich companies\b',
            r'\bwho provides\b'
        ]
        
        # Level 3: Deep dive / comparison questions
        deep_dive_patterns = [
            r'\bcompare\b',
            r'\bdifference between\b',
            r'\bpros and cons\b',
            r'\bmore details?\b.*\b(about|on)\b',
            r'\bspecifications?\b',
            r'\bpricing\b',
            r'\bcontact\b',
            r'\bhow (do|can) i\b'
        ]
        
        import re
        
        # Check patterns in order (deepest first)
        for pattern in deep_dive_patterns:
            if re.search(pattern, query_lower):
                self.conversation_depth = 3
                return "deep_dive"
        
        for pattern in specific_patterns:
            if re.search(pattern, query_lower):
                self.conversation_depth = max(2, self.conversation_depth)
                return "specific"
        
        for pattern in category_patterns:
            if re.search(pattern, query_lower):
                self.conversation_depth = max(1, self.conversation_depth)
                return "category"
        
        for pattern in general_patterns:
            if re.search(pattern, query_lower):
                self.conversation_depth = 0
                return "general"
        
        # If we have conversation history, assume it's at least category level
        if len(self.history) >= 2:
            return "category" if self.conversation_depth == 0 else "specific"
        
        return "general"
    
    def get_dynamic_k_value(self, query_depth: str) -> int:
        """
        Get optimal k-value for retrieval based on query depth.
        
        Args:
            query_depth: Query depth level
            
        Returns:
            Optimal k value for document retrieval
        """
        k_mapping = {
            "general": self.config.get("retriever.k_by_depth.level_0", 5),
            "category": self.config.get("retriever.k_by_depth.level_1", 10),
            "specific": self.config.get("retriever.k_by_depth.level_2", 15),
            "deep_dive": self.config.get("retriever.k_by_depth.level_3", 20)
        }
        
        k = k_mapping.get(query_depth, 10)
        self.logger.info(f"Query depth: {query_depth} → k={k}")
        return k
    
    def is_follow_up_query(self, query: str) -> bool:
        """
        Determine if current query is a follow-up to previous conversation.
        
        Args:
            query: Current query
            
        Returns:
            True if follow-up, False if new topic
        """
        if not self.history:
            return False
        
        # Follow-up indicators
        follow_up_patterns = [
            r'\b(what about|how about|and|also|more|tell me more)\b',
            r'\b(that|those|these|it|them)\b',
            r'\bwhat else\b',
            r'\bany other\b',
            r'^(and|but|so|also|additionally)\b'
        ]
        
        query_lower = query.lower()
        import re
        
        for pattern in follow_up_patterns:
            if re.search(pattern, query_lower):
                self.logger.debug("Detected follow-up query")
                return True
        
        # Check if query references recent topics
        if len(self.history) >= 2:
            last_user_msg = None
            for msg in reversed(self.history):
                if isinstance(msg, HumanMessage):
                    last_user_msg = msg.content.lower()
                    break
            
            if last_user_msg:
                # Extract key terms from last query
                last_terms = set(last_user_msg.split())
                current_terms = set(query_lower.split())
                
                # If significant overlap, it's likely a follow-up
                overlap = len(last_terms & current_terms)
                if overlap >= 2:
                    self.logger.debug(f"Topic continuity detected (overlap={overlap})")
                    return True
        
        return False
    
    def enhance_query_with_context(self, query: str) -> str:
        """
        Enhance query with conversation context for better retrieval.
        
        Args:
            query: Original user query
            
        Returns:
            Enhanced query with context
        """
        # If no history or not a follow-up, return original
        if not self.is_follow_up_query(query):
            return query
        
        # Get recent context
        context = self.get_conversation_context()
        
        # Build enhanced query using LLM
        enhancement_prompt = f"""Given this conversation context and current query, create an enhanced standalone query that includes relevant context.

Conversation Context:
{context}

Current Query: {query}

Enhanced Standalone Query (keep it concise, one sentence):"""
        
        try:
            response = self.llm.invoke([HumanMessage(content=enhancement_prompt)])
            enhanced = response.content.strip()
            
            self.logger.info(f"Enhanced query: {query} → {enhanced}")
            return enhanced
            
        except Exception as e:
            self.logger.warning(f"Query enhancement failed: {e}. Using original query.")
            return query
    
    def _analyze_conversation_depth(self, query: str):
        """
        Internal method to update conversation depth.
        
        Args:
            query: User's query
        """
        depth_level = self.analyze_query_depth(query)
        
        # Map string level to numeric depth
        depth_map = {
            "general": 0,
            "category": 1,
            "specific": 2,
            "deep_dive": 3
        }
        
        self.conversation_depth = depth_map.get(depth_level, 0)
    
    def _manage_history_size(self):
        """
        Manage history size to prevent memory bloat.
        Keeps only the most recent exchanges.
        """
        max_messages = self.max_history * 2  # Each exchange = 2 messages
        
        if len(self.history) > max_messages:
            # Keep only recent messages
            self.history = self.history[-max_messages:]
            self.logger.debug(f"Trimmed history to {len(self.history)} messages")
    
    def reset(self):
        """Reset conversation memory."""
        self.history = []
        self.conversation_depth = 0
        self.last_topic = None
        self.logger.info("Conversation memory reset")
    
    def get_stats(self) -> Dict:
        """
        Get conversation statistics.
        
        Returns:
            Dictionary with stats
        """
        return {
            "total_messages": len(self.history),
            "exchanges": len(self.history) // 2,
            "conversation_depth": self.conversation_depth,
            "has_context": len(self.history) > 0
        }
