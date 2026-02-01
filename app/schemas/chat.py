# app/schemas/chat.py
from pydantic import BaseModel

class ChatReq(BaseModel):
    message: str

class ChatRes(BaseModel):
    reply: str