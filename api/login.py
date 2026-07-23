import json

from fastapi import APIRouter
from fastapi import HTTPException

from api.schemas import LoginRequest

from security.jwt_handler import (
    create_access_token
)

router = APIRouter(tags=["Auth"])


@router.post("/login")
def login(request: LoginRequest):

    with open("data/users.json") as f:
        users = json.load(f)

    user = next(
        (
            u for u in users
            if u["username"] == request.username
        ),
        None
    )

    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    if user["password"] != request.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = create_access_token(
        user["username"],
        user["role"]
    )

    return {
        "access_token": token,
        "role": user["role"]
    }