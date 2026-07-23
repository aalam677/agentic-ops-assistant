from typing import TypedDict, List, Optional


class AgentState(TypedDict):
    session_id: str
    user_message: str
    messages: List[str]
    route: str
    tool_result: Optional[dict]
    approval_required: bool
    pending_order_id: Optional[str]
    approved: Optional[bool]