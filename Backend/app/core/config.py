import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

def required(name):
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} is missing in Backend/.env")
    return value

MONGODB_URI = required("MONGODB_URI")
MONGODB_DB_NAME = os.getenv("MONGODB_DB_NAME", "healthcare_assistant")
JWT_SECRET = required("JWT_SECRET")
JWT_EXPIRE_MINUTES = int(os.getenv("JWT_EXPIRE_MINUTES", "60"))
GROQ_API_KEY = required("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
FRONTEND_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")
COOKIE_SECURE = os.getenv("COOKIE_SECURE", "false").lower() == "true"
COOKIE_SAMESITE = os.getenv("COOKIE_SAMESITE", "lax")
INDEX_PATH = str(BASE_DIR / "vectorstore" / "db_faiss")
DATA_DIR = BASE_DIR / "data"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
