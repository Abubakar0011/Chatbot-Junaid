"""Query rewriting chain for improving retrieval."""

import logging
from typing import Dict

from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

from src.utils.config import Config
from src.utils.logger import setup_logger


class RewriteChain:
    """Chain for rewriting queries to improve retrieval."""
    
    def __init__(self, config: Config):
        """
        Initialize the rewrite chain.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.logger = setup_logger(__name__)
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=config.llm_model,
            temperature=config.llm_temperature,
            openai_api_key=config.openai_api_key
        )
        
        self.logger.info("Initialized RewriteChain")
    
    def rewrite(self, state: Dict) -> Dict:
        """
        Transform the query to produce a better question.
        
        Args:
            state: Current agent state containing messages
            
        Returns:
            Updated state with rewritten question
        """
        print("---TRANSFORM QUERY---")
        self.logger.debug("Rewriting query")
        
        messages = state["messages"]
        question = messages[0].content
        
        # Create rewrite prompt
        rewrite_message = HumanMessage(
            content=f"""Look at the input and try to reason about the underlying semantic intent / meaning.

Here is the initial question:
------- 
{question}
-------

Formulate an improved question that would better retrieve relevant information:"""
        )
        
        # Get rewritten question
        response = self.llm.invoke([rewrite_message])
        
        self.logger.info(f"Rewritten query: {response.content}")
        return {"messages": [response]}
