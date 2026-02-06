"""Agent state definition for LangGraph workflow."""

from typing import Annotated, Sequence, Optional
from typing_extensions import TypedDict

from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages


class AgentState(TypedDict):
    """
    State for the agent workflow.
    
    The add_messages function defines how messages should be updated.
    By default, messages are replaced. add_messages appends new messages.
    
    Additional fields:
    - conversation_history: Full conversation context
    - query_depth: Current query depth level
    - enhanced_query: Context-enhanced version of original query
    """
    messages: Annotated[Sequence[BaseMessage], add_messages]
    conversation_history: Optional[str]
    query_depth: Optional[str]
    enhanced_query: Optional[str]
