from pymongo import MongoClient
from .config import MONGODB_URI, MONGODB_DB_NAME

client = MongoClient(MONGODB_URI, serverSelectionTimeoutMS=10000)
db = client[MONGODB_DB_NAME]
users, conversations, messages = db["users"], db["conversations"], db["messages"]

def create_indexes():
    users.create_index("mobile", unique=True)
    conversations.create_index([("user_id", 1), ("updated_at", -1)])
    messages.create_index([("conversation_id", 1), ("created_at", 1)])
