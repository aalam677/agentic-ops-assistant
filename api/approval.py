from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from api.schemas import ApprovalRequest

from security.auth import (
    require_approver
)

from memory import (
    pending_approvals
)

from tools.refund_tool import (
    calculate_refund
)

router = APIRouter(tags=["Approval"])


@router.post("/approve")
def approve(
    request: ApprovalRequest,
    user=Depends(require_approver)
):

    session = pending_approvals.get(
        request.session_id
    )

    if not session:

        raise HTTPException(
            404,
            "No pending approval"
        )

    if not request.approved:

        return {
            "status": "rejected"
        }

    refund_result = (
        calculate_refund.invoke(
            {
                "order_id":
                session["pending_order_id"]
            }
        )
    )

    session["approved"] = True

    session["tool_result"] = refund_result

    return {
        "status": "approved",
        "result": refund_result
    }