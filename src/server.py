from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .router_summarize import router as summarize_router
from .router_chat import router as chat_router

app = FastAPI(title="RAG Summarizer & Chat API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(summarize_router)
app.include_router(chat_router)

@app.get("/")
async def root():
    return {"ok": True, "routes": ["/summarize", "/chat"]}