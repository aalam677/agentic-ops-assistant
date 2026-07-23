import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "hackathon-secret"
)

ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 60