from fastapi import APIRouter
from fastapi import Depends

from api.schemas import ChatRequest

from security.auth import (
    get_current_user
)

from graph.workflow import graph

from memory import (
    conversation_store
)

router = APIRouter(tags=["Chat"])


@router.post("/chat")
def chat(
    request: ChatRequest,
    user=Depends(get_current_user)
):

    state = {
        "session_id": request.session_id,
        "user_message": request.message,
        "messages": [],
        "route": "",
        "tool_result": None,
        "approval_required": False,
        "pending_order_id": None,
        "approved": None
    }

    result = graph.invoke(state)

    conversation_store[
        request.session_id
    ] = result

    if result["approval_required"]:

        return {
            "status": "approval_required",
            "session_id": request.session_id,
            "order_id":
                result["pending_order_id"]
        }

    return {
        "status": "completed",
        "data":
            result["tool_result"]
    }