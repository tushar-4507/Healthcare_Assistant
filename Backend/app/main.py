from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core import config, database
from .routes import auth, chat, conversations

@asynccontextmanager
async def lifespan(app):
    database.create_indexes()
    yield

app = FastAPI(title="Healthcare Assistant API", version="3.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[config.FRONTEND_URL, "http://127.0.0.1:5173"],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
for module in (auth, conversations, chat):
    app.include_router(module.router)

@app.get("/")
def health():
    return {"status": "ok"}
