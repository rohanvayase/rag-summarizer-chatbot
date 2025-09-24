from fastapi import APIRouter
from pydantic import BaseModel
from .retriever import Retriever
from .llm import generate

router = APIRouter(prefix="/chat", tags=["chat"])

SYSTEM = (
    "You are a helpful assistant. Answer ONLY using the provided context. "
    "Cite sources as [doc_id:chunk_id]. If the answer is not in context, say you don't know."
)

class ChatRequest(BaseModel):
    question: str
    top_k: int | None = None

@router.post("")
async def chat(req: ChatRequest):
    r = Retriever()
    hits = r.topk(req.question, req.top_k)
    ctx_lines = []
    cite_map = []
    for score, row in hits:
        cite = f"[{row['doc_id']}:{row['chunk_id']}]"
        cite_map.append(cite)
        ctx_lines.append(f"{cite} {row['text']}")
    context = "\n\n".join(ctx_lines) or "(no context)"
    prompt = (
        f"System: {SYSTEM}\n\n"
        f"Context:\n{context}\n\n"
        f"User Question: {req.question}\n\n"
        "Answer:"
    )
    answer = generate(prompt)
    return {"answer": answer, "citations": cite_map, "hits": hits}