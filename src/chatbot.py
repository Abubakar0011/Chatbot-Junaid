"""HealthBizHub RAG Chatbot - Main chatbot class."""

import logging
from pathlib import Path
from typing import Optional, Dict, Any

from src.agents.workflow import AgenticRAGWorkflow
from src.embeddings.embedding_manager import EmbeddingManager
from src.retrievers.vector_retriever import VectorRetriever
from src.memory.conversation_memory import ConversationMemory
from src.utils.config import Config
from src.utils.logger import setup_logger
from src.utils.query_classifier import QueryClassifier
from entity_matcher import EntityMatcher


class HealthBizHubChatbot:
    """Main chatbot class for HealthBizHub RAG system."""
    
    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize the HealthBizHub chatbot.
        
        Args:
            config_path: Path to configuration file (optional)
        """
        # Load configuration
        self.config = Config(config_path)
        self.logger = setup_logger(__name__)
        
        # Initialize components
        self.embedding_manager = None
        self.vector_retriever = None
        self.workflow = None
        self.conversation_memory = None
        self.entity_matcher = None
        self.query_classifier = QueryClassifier()
        self.last_entities = []  # Store extracted entities from last response
        self.should_show_cards = False  # Flag for intelligent card display
        
        self.logger.info("HealthBizHub Chatbot initialized")
    
    def setup(self, rebuild_index: bool = False):
        """
        Set up the chatbot components.
        
        Args:
            rebuild_index: Whether to rebuild the vector store index
        """
        self.logger.info("Setting up chatbot components...")
        
        # Initialize embedding manager
        self.embedding_manager = EmbeddingManager(self.config)
        
        # Initialize vector retriever
        self.vector_retriever = VectorRetriever(self.config, self.embedding_manager)
        
        # Load or create vector store
        vector_store_path = Path(self.config.vector_store_path)
        
        if rebuild_index or not vector_store_path.exists():
            self.logger.info("Building vector store index...")
            self.vector_retriever.create_vector_store()
        else:
            self.logger.info("Loading existing vector store...")
            self.vector_retriever.load_existing_vector_store()
        
        # Get retriever
        self.vector_retriever.get_retriever()
        
        # Initialize conversation memory if enabled
        if self.config.get("memory.enable", True):
            max_history = self.config.get("memory.max_history", 10)
            self.conversation_memory = ConversationMemory(
                self.config,
                max_history=max_history
            )
            self.logger.info("Conversation memory initialized")
        
        # Initialize workflow
        self.workflow = AgenticRAGWorkflow(
            self.config,
            self.vector_retriever,
            self.conversation_memory
        )
        
        # Initialize entity matcher
        self.entity_matcher = EntityMatcher()
        
        self.logger.info("Chatbot setup complete!")
    
    def chat(self, question: str, max_retries: int = 3) -> str:
        """
        Chat with the bot with retry logic for network errors.
        
        Args:
            question: User's question
            max_retries: Maximum number of retry attempts
            
        Returns:
            Bot's response
        """
        if self.workflow is None:
            raise RuntimeError("Chatbot not set up. Call setup() first.")
        
        # Add user message to memory
        if self.conversation_memory:
            self.conversation_memory.add_user_message(question)
        
        # Retry logic for connection errors
        import time
        for attempt in range(max_retries):
            try:
                result = self.workflow.invoke(question)
                
                # Extract the final answer
                messages = result.get("messages", [])
                response_text = None
                
                if messages:
                    last_message = messages[-1]
                    if isinstance(last_message, str):
                        response_text = last_message
                    elif hasattr(last_message, 'content'):
                        response_text = last_message.content
                    else:
                        response_text = str(last_message)
                
                if not response_text:
                    response_text = "I couldn't generate a response. Please try again."
                
                # Intelligent card display: Classify query first
                classification = self.query_classifier.should_show_cards(question)
                self.should_show_cards = classification['show_cards']
                
                # Only extract entities if cards should be shown
                if self.should_show_cards and self.entity_matcher:
                    # Match entities from BOTH question AND response
                    # This ensures we show cards for what's actually discussed
                    combined_text = f"{question} {response_text}"
                    self.last_entities = self.entity_matcher.find_entities(
                        query=combined_text,
                        threshold=0.5  # Slightly lower threshold for better recall
                    )
                    self.logger.info(
                        f"Cards will be shown: {classification['reason']} "
                        f"({len(self.last_entities)} entities found)"
                    )
                else:
                    self.last_entities = []
                    if not self.should_show_cards:
                        self.logger.info(
                            f"Cards skipped: {classification['reason']}"
                        )
                
                # Add AI response to memory
                if self.conversation_memory and response_text:
                    self.conversation_memory.add_ai_message(response_text)
                
                return response_text
                
            except Exception as e:
                error_msg = str(e).lower()
                # Check if it's a retryable error
                retryable_keywords = [
                    'connection', 'timeout', 'network', 'rate limit'
                ]
                is_retryable = any(
                    keyword in error_msg for keyword in retryable_keywords
                )
                
                if is_retryable:
                    if attempt < max_retries - 1:
                        wait_time = 2 ** attempt  # Exponential backoff
                        self.logger.warning(
                            f"Connection error on attempt "
                            f"{attempt + 1}/{max_retries}. "
                            f"Retrying in {wait_time}s..."
                        )
                        time.sleep(wait_time)
                        continue
                    else:
                        self.logger.error(
                            f"Failed after {max_retries} attempts: {e}"
                        )
                        raise
                else:
                    # Non-retryable error, raise immediately
                    self.logger.error(f"Non-retryable error: {e}")
                    raise
        
        return (
            "I couldn't generate a response after multiple attempts. "
            "Please check your connection."
        )
    
    def stream_chat(self, question: str):
        """
        Stream chat responses.
        
        Args:
            question: User's question
            
        Yields:
            Workflow updates
        """
        if self.workflow is None:
            raise RuntimeError("Chatbot not set up. Call setup() first.")
        
        for update in self.workflow.stream(question):
            yield update
    
    def visualize_workflow(self, output_path: str = "workflow.png"):
        """
        Visualize the workflow graph.
        
        Args:
            output_path: Path to save the visualization
        """
        if self.workflow is None:
            raise RuntimeError("Chatbot not set up. Call setup() first.")
        
        return self.workflow.visualize(output_path)
    
    def interactive_chat(self):
        """Start an interactive chat session."""
        if self.workflow is None:
            raise RuntimeError("Chatbot not set up. Call setup() first.")
        
        print("\n" + "="*60)
        print("  HealthBizHub RAG Chatbot")
        print("="*60)
        print("Type 'quit', 'exit', or 'q' to end the conversation.")
        print("="*60 + "\n")
        
        while True:
            try:
                # Get user input
                question = input("You: ").strip()
                
                # Check for exit commands
                if question.lower() in ['quit', 'exit', 'q']:
                    print(
                        "\nThank you for using HealthBizHub Chatbot. "
                        "Goodbye!"
                    )
                    break
                
                if not question:
                    continue
                
                # Get response
                print("\nBot: ", end="", flush=True)
                response = self.chat(question)
                print(response)
                print()
                
            except KeyboardInterrupt:
                print("\n\nInterrupted. Goodbye!")
                break
            except Exception as e:
                self.logger.error(f"Error in chat: {e}")
                print(f"\nError: {e}\n")
