from typing import TypedDict, Optional, Annotated
from langgraph.graph import add_messages


class CustomerSupportState(TypedDict):
    messages: Annotated[list, add_messages]
    name: Optional[str]
    query: str
    query_category: str
    memory_context: str
    kb_context: str
    requires_approval: bool
    approved: bool
    response: str
