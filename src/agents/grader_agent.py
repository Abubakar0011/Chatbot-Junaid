"""Grader agent for document relevance assessment."""

import logging
from typing import Dict, Literal

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field

from src.utils.config import Config
from src.utils.logger import setup_logger


class GradeScore(BaseModel):
    """Binary score for relevance check."""
    binary_score: str = Field(description="Relevance score 'yes' or 'no'")


class GraderAgent:
    """Agent that grades the relevance of retrieved documents."""
    
    def __init__(self, config: Config):
        """
        Initialize the grader agent.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.logger = setup_logger(__name__)
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=config.llm_model,
            temperature=0.0,
            openai_api_key=config.openai_api_key
        )
        
        # Create LLM with structured output
        self.llm_with_tool = self.llm.with_structured_output(GradeScore)
        
        # Create prompt (made more lenient to avoid unnecessary rewrites)
        self.prompt = PromptTemplate(
            template="""You are a grader assessing relevance of a retrieved document to a user question.
            
Here is the retrieved document:
{context}

Here is the user question:
{question}

INSTRUCTIONS:
- Grade as 'yes' if the document has ANY information that could help answer the question
- Be VERY LENIENT - even tangentially related content should be 'yes'
- Only grade as 'no' if the document is COMPLETELY UNRELATED (different topic entirely)
- Partial matches, related concepts, or contextual information = 'yes'
- If uncertain, default to 'yes' to avoid unnecessary query rewrites

Give a binary score 'yes' or 'no' to indicate whether the document is relevant to the question.""",
            input_variables=["context", "question"],
        )
        
        # Create chain
        self.chain = self.prompt | self.llm_with_tool
        
        self.logger.info("Initialized GraderAgent")
    
    def grade(self, state: Dict) -> Literal["generate", "rewrite"]:
        """
        Determine whether retrieved documents are relevant to the question.
        
        Args:
            state: Current agent state containing messages
            
        Returns:
            Decision: "generate" if documents are relevant, "rewrite" if not
        """
        print("---CHECK RELEVANCE---")
        self.logger.debug("Grading document relevance")
        
        messages = state["messages"]
        last_message = messages[-1]
        
        # Extract question and documents
        question = messages[0].content
        docs = last_message.content
        
        # Grade documents
        scored_result = self.chain.invoke({"question": question, "context": docs})
        score = scored_result.binary_score
        
        if score == "yes":
            print("---DECISION: DOCS RELEVANT---")
            self.logger.info("Documents are relevant")
            return "generate"
        else:
            print("---DECISION: DOCS NOT RELEVANT---")
            self.logger.info("Documents are not relevant, will rewrite query")
            return "rewrite"
