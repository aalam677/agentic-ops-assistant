from fastapi import APIRouter
from fastapi import Depends

from security.auth import (
    get_current_user
)

from memory import (
    conversation_store
)

router = APIRouter(tags=["Status"])


@router.get(
    "/status/{session_id}"
)
def get_status(
    session_id: str,
    user=Depends(get_current_user)
):

    state = conversation_store.get(
        session_id
    )

    if not state:

        return {
            "status": "not_found"
        }

    return state