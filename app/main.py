import os
import boto3
from fastapi import FastAPI
from pydantic import BaseModel
from app.api.v1.chat import router as chat_router

app = FastAPI()

REGION = os.getenv("AWS_REGION", "us-east-1")
MODEL_ID = os.getenv("BEDROCK_MODEL_ID", "anthropic.claude-3-haiku-20240307-v1:0")

client = boto3.client("bedrock-runtime", region_name=REGION)


class ChatReq(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"ok": True}

app.include_router(chat_router, prefix="/api/v1")
