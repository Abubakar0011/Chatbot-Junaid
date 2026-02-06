"""LangGraph workflow orchestration for the agentic RAG system."""

import logging
from typing import Optional

from langgraph.graph import END, StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition

from src.agents.state import AgentState
from src.agents.base_agent import BaseAgent
from src.agents.grader_agent import GraderAgent
from src.chains.rag_chain import RAGChain
from src.chains.rewrite_chain import RewriteChain
from src.retrievers.vector_retriever import VectorRetriever
from src.memory.conversation_memory import ConversationMemory
from src.utils.config import Config
from src.utils.logger import setup_logger


class AgenticRAGWorkflow:
    """Orchestrates the agentic RAG workflow with memory and hybrid retrieval."""
    
    def __init__(
        self,
        config: Config,
        vector_retriever: VectorRetriever,
        conversation_memory: Optional[ConversationMemory] = None
    ):
        """
        Initialize the workflow.
        
        Args:
            config: Configuration object
            vector_retriever: Vector retriever instance
            conversation_memory: Conversation memory manager (optional)
        """
        self.config = config
        self.vector_retriever = vector_retriever
        self.conversation_memory = conversation_memory
        self.logger = setup_logger(__name__)
        
        # Get retriever tool
        self.retriever_tool = vector_retriever.create_retriever_tool()
        
        # Initialize agents and chains
        self.base_agent = BaseAgent(config, tools=[self.retriever_tool])
        self.grader_agent = GraderAgent(config)
        self.rag_chain = RAGChain(config)
        self.rewrite_chain = RewriteChain(config)
        
        # Build workflow
        self.graph = self._build_workflow()
        
        self.logger.info("Initialized AgenticRAGWorkflow with memory support")
    
    def _build_workflow(self):
        """Build the LangGraph workflow."""
        # Define workflow
        workflow = StateGraph(AgentState)
        
        # Add nodes
        workflow.add_node("agent", self.base_agent.invoke)
        
        # Retrieval node using ToolNode
        retrieve = ToolNode([self.retriever_tool])
        workflow.add_node("retrieve", retrieve)
        
        # Add rewrite and generate nodes
        workflow.add_node("rewrite", self.rewrite_chain.rewrite)
        workflow.add_node("generate", self.rag_chain.generate)
        
        # Add edges
        # Start with agent
        workflow.add_edge(START, "agent")
        
        # Conditional edge from agent: decide whether to retrieve or end
        workflow.add_conditional_edges(
            "agent",
            tools_condition,
            {
                "tools": "retrieve",
                END: END,
            },
        )
        
        # Conditional edge from retrieve: grade documents
        if self.config.get("agent.enable_grading", True):
            workflow.add_conditional_edges(
                "retrieve",
                self.grader_agent.grade,
            )
        else:
            # Skip grading, always generate
            workflow.add_edge("retrieve", "generate")
        
        # After generation, end
        workflow.add_edge("generate", END)
        
        # After rewrite, go back to agent
        workflow.add_edge("rewrite", "agent")
        
        # Compile workflow with recursion limit
        graph = workflow.compile(
            checkpointer=None,  # No checkpointing for now
            debug=False
        )
        
        self.logger.info("Workflow built successfully")
        return graph
    
    def invoke(self, question: str) -> dict:
        """
        Invoke the workflow with a question and conversation context.
        
        Args:
            question: User's question
            
        Returns:
            Response from the workflow
        """
        self.logger.info(f"Processing question: {question}")
        
        # Prepare initial state
        initial_state = {"messages": [question]}
        
        # Add conversation context if memory is available
        if self.conversation_memory:
            # Get conversation history
            history = self.conversation_memory.get_formatted_history(include_last_n=5)
            initial_state["conversation_history"] = history
            
            # Analyze query depth
            query_depth = self.conversation_memory.analyze_query_depth(question)
            initial_state["query_depth"] = query_depth
            
            # Enhance query if it's a follow-up and context enhancement is enabled
            if self.config.get("memory.enable_context_enhancement", True):
                enhanced = self.conversation_memory.enhance_query_with_context(question)
                if enhanced != question:
                    initial_state["enhanced_query"] = enhanced
                    self.logger.info(f"Query enhanced: {question} → {enhanced}")
        
        # Invoke with recursion limit (increased for complex queries)
        result = self.graph.invoke(
            initial_state,
            {"recursion_limit": 20}
        )
        
        return result
    
    def stream(self, question: str):
        """
        Stream the workflow execution.
        
        Args:
            question: User's question
            
        Yields:
            Workflow updates
        """
        self.logger.info(f"Streaming question: {question}")
        
        for update in self.graph.stream({"messages": [question]}):
            yield update
    
    def visualize(self, output_path: Optional[str] = None):
        """
        Visualize the workflow graph.
        
        Args:
            output_path: Path to save the visualization (PNG file)
            
        Returns:
            Graph visualization as PNG bytes
        """
        try:
            graph_png = self.graph.get_graph(xray=True).draw_mermaid_png()
            
            if output_path:
                with open(output_path, 'wb') as f:
                    f.write(graph_png)
                self.logger.info(f"Workflow visualization saved to {output_path}")
            
            return graph_png
        except Exception as e:
            self.logger.error(f"Error visualizing workflow: {e}")
            return None
