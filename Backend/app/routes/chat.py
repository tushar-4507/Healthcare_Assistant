import json, logging
from datetime import datetime, timezone
from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from ..core.database import conversations, messages
from ..core.security import current_user
from ..schemas import ChatQuery
from ..services import rag, safety
from .conversations import new_conversation, owned, public

router = APIRouter()
GREETINGS = {"hi", "hello", "hey", "good morning", "good evening", "namaste", "नमस्ते", "नमस्कार"}

def save(conversation, user, role, content, **extra):
    messages.insert_one({"conversation_id": conversation["_id"], "user_id": user["_id"], "role": role,
                         "content": content, "created_at": datetime.now(timezone.utc), **extra})

@router.post("/chat")
def chat(body: ChatQuery, user=Depends(current_user)):
    query = body.query.strip()
    conv = owned(body.conversation_id, user) if body.conversation_id else new_conversation(user)

    def events():
        line = lambda **data: json.dumps(data, ensure_ascii=False) + "\n"
        emergency = safety.is_emergency(query)
        text, sources = "", []
        try:
            if emergency:  # shown first, without waiting for the AI
                text = safety.MESSAGE
                yield line(type="token", text=text, emergency=True)
            recent = list(messages.find({"conversation_id": conv["_id"]}).sort("created_at", -1).limit(6))
            history = "\n".join(f"{m['role']}: {m['content'][:500]}" for m in reversed(recent)) or "None"
            save(conv, user, "user", query)
            if query.lower().strip(" !.?") in GREETINGS:
                pieces = ["👋 Hello! How can I help you today?"]
            else:
                sources, pieces = rag.answer_stream(query, history)
            for piece in pieces:
                piece = piece.replace("**", "")
                text += piece
                yield line(type="token", text=piece)
            save(conv, user, "assistant", text, sources=sources, emergency=emergency)
            if conv["title"] == "New Chat":
                conv["title"] = query[:40]
            conv["updated_at"] = datetime.now(timezone.utc)
            conversations.update_one({"_id": conv["_id"]}, {"$set": {"title": conv["title"], "updated_at": conv["updated_at"]}})
            yield line(type="done", sources=sources, conversation=public(conv))
        except Exception:
            logging.exception("Chat failed")
            yield line(type="error", detail="Could not get an answer. Please try again.")

    return StreamingResponse(events(), media_type="application/x-ndjson")
