from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException
from ..core.database import conversations, messages
from ..core.security import current_user
from ..schemas import ConversationCreate

router = APIRouter(prefix="/conversations")

def public(c):
    return {"id": str(c["_id"]), "title": c["title"],
            "created_at": c["created_at"].isoformat(), "updated_at": c["updated_at"].isoformat()}

def owned(conversation_id, user):
    if not ObjectId.is_valid(conversation_id):
        raise HTTPException(400, "Invalid conversation id")
    found = conversations.find_one({"_id": ObjectId(conversation_id), "user_id": user["_id"]})
    if not found:
        raise HTTPException(404, "Conversation not found")
    return found

def new_conversation(user, title="New Chat"):
    now = datetime.now(timezone.utc)
    doc = {"user_id": user["_id"], "title": title, "created_at": now, "updated_at": now}
    conversations.insert_one(doc)
    return doc

@router.get("")
def list_all(user=Depends(current_user)):
    return {"conversations": [public(c) for c in conversations.find({"user_id": user["_id"]}).sort("updated_at", -1)]}

@router.post("")
def create(body: ConversationCreate, user=Depends(current_user)):
    return {"conversation": public(new_conversation(user, body.title))}

@router.get("/{conversation_id}/messages")
def history(conversation_id: str, user=Depends(current_user)):
    found = owned(conversation_id, user)
    return {"messages": [{"id": str(m["_id"]), "role": m["role"], "content": m["content"],
                          "sources": m.get("sources", []), "emergency": m.get("emergency", False)}
                         for m in messages.find({"conversation_id": found["_id"]}).sort("created_at", 1)]}

@router.delete("/{conversation_id}")
def delete(conversation_id: str, user=Depends(current_user)):
    found = owned(conversation_id, user)
    messages.delete_many({"conversation_id": found["_id"]})
    conversations.delete_one({"_id": found["_id"]})
    return {"message": "Conversation deleted"}
