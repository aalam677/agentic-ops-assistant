import json

from fastapi import (
    Depends,
    HTTPException
)

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from security.jwt_handler import (
    decode_token
)

security = HTTPBearer()


def get_current_user(
    credentials:
    HTTPAuthorizationCredentials
    = Depends(security)
):

    payload = decode_token(
        credentials.credentials
    )

    if not payload:

        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return payload


def require_approver(
    user=Depends(get_current_user)
):
    print(user)

    if user["role"] != "approver":
        raise HTTPException(
            status_code=403,
            detail="Approver role required"
        )

    return user