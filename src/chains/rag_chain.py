"""RAG chain for answer generation."""
import logging
from typing import Dict

from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from src.utils.config import Config
from src.utils.logger import setup_logger
# Entity extractor and card generator will be rebuilt with real data
# from src.utils.entity_extractor import EntityExtractor
# from src.utils.card_generator import CardGenerator


class RAGChain:
    """Chain for generating answers using retrieved documents."""
    
    def __init__(self, config: Config):
        """
        Initialize the RAG chain.
        
        Args:
            config: Configuration object
        """
        self.config = config
        self.logger = setup_logger(__name__)
        
        # Entity extraction and card generation disabled until rebuilt
        # self.entity_extractor = EntityExtractor()
        # self.card_generator = CardGenerator()
        
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=config.llm_model,
            temperature=config.llm_temperature,
            openai_api_key=config.openai_api_key
        )
        
        # Enhanced conversational prompt with memory support
        self.prompt = PromptTemplate(
            template="""You are a helpful and professional assistant for HealthBizHub.

Your tone should be friendly, clear, detailed, and factual.

CONVERSATION HISTORY:
{conversation_history}

CURRENT QUESTION:
{question}

RETRIEVED INFORMATION:
{context}

RESPONSE GUIDELINES:
1. ALWAYS provide DETAILED, COMPREHENSIVE answers - not brief summaries
2. Reference previous conversation context when relevant (user is continuing a discussion)
3. For general questions: Provide thorough overview with key details
4. For category questions: List ALL relevant items with descriptions
5. For specific questions: Provide in-depth information with examples
6. Use clear structure: bullet points, sections, or numbered lists
7. ALWAYS include specific company/product names when discussing services
8. Use emojis for visual clarity (📧 🌐 📞 📍 ✨ 🏥 💊 🔬)
9. End with ONE relevant follow-up question to continue the conversation

IMPORTANT RULES:
- Provide DETAILED responses (not brief summaries)
- Reference conversation history to maintain context
- Use information ONLY from the provided RETRIEVED INFORMATION
- ALWAYS mention specific company/product names (e.g., "Cerbo", "Practice Better") when relevant
- Be honest if specific information is not available
- Structure long responses with clear sections
- Include ALL relevant details from the context
- Maintain conversation continuity
- When mentioning companies/products, provide their names clearly

EXAMPLES:

If asked "What is HealthBizHub?":
Provide: Complete overview, mission, key features, services, value proposition (4-6 paragraphs)

If asked "What services?" (follow-up):
Provide: Detailed list of ALL service categories with descriptions and examples

If asked "Tell me about AI services" (deeper follow-up):
Provide: Comprehensive details about AI services, companies offering them, specific features

YOUR DETAILED RESPONSE:""",
            input_variables=["question", "context", "conversation_history"]
        )
        
        # Create chain
        self.chain = self.prompt | self.llm | StrOutputParser()
        
        self.logger.info("Initialized RAGChain")
    
    def generate(self, state: Dict) -> Dict:
        """
        Generate answer based on retrieved documents and conversation history.
        
        Args:
            state: Current agent state containing messages and conversation history
            
        Returns:
            Updated state with generated answer
        """
        print("---GENERATE---")
        self.logger.debug("Generating answer")
        
        messages = state["messages"]
        question = messages[0].content
        last_message = messages[-1]
        
        # Get retrieved documents
        docs = last_message.content
        
        # Get conversation history (if available)
        conversation_history = state.get("conversation_history", "No previous conversation.")
        
        # Generate response with conversation context
        response = self.chain.invoke({
            "context": docs,
            "question": question,
            "conversation_history": conversation_history
        })
        
        # Entity cards disabled until rebuilt with real data
        # Will be re-enabled after building knowledge base
        
        self.logger.info("Generated answer successfully")
        return {"messages": [response]}
