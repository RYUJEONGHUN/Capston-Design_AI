from fastapi import FastAPI
from app.api.v1.chat import router as chat_router

app = FastAPI()

@app.get("/health")
def health():
    return {"ok": True}

app.include_router(chat_router, prefix="/api/v1")
