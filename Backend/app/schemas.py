from pydantic import BaseModel, Field

class Login(BaseModel):
    mobile: str = Field(pattern=r"^\d{10}$")
    password: str = Field(min_length=1, max_length=128)

class Signup(Login):
    name: str = Field(min_length=2, max_length=80)
    password: str = Field(min_length=6, max_length=128)

class ChatQuery(BaseModel):
    query: str = Field(min_length=1, max_length=4000)
    conversation_id: str | None = None

class ConversationCreate(BaseModel):
    title: str = Field("New Chat", min_length=1, max_length=100)
