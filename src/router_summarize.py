from fastapi import APIRouter
from pydantic import BaseModel

from .summarizer import map_reduce_summarize

router = APIRouter(prefix="/summarize", tags=["summarize"])

class SummarizeRequest(BaseModel):
    chunks: list[str]

@router.post("")
async def summarize(req: SummarizeRequest):
    summary = map_reduce_summarize(req.chunks)
    return {"summary": summary}