from fastapi import FastAPI

from api.login import router as login_router
from api.chat import router as chat_router
from api.approval import router as approval_router
from api.status import router as status_router

app = FastAPI()

app.include_router(login_router)
app.include_router(chat_router)
app.include_router(approval_router)
app.include_router(status_router)