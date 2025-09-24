from __future__ import annotations
from typing import List
from .llm import generate

MAP_PROMPT = (
    "You are an expert technical writer. Summarize the following passage in 4-6 sentences, "
    "preserving key facts, equations, and terminology.\n\nPASSAGE:\n{chunk}\n\nSUMMARY:"
)

REDUCE_PROMPT = (
    "You are an expert editor. Combine the partial summaries into a concise 1-2 paragraph executive summary "
    "with bullet points for key takeaways. Keep it factual and neutral.\n\nPARTIAL SUMMARIES:\n{summaries}\n\nFINAL SUMMARY:"
)

def map_reduce_summarize(chunks: List[str]) -> str:
    partials = [generate(MAP_PROMPT.format(chunk=c)) for c in chunks]
    merged = "\n\n".join(partials)
    return generate(REDUCE_PROMPT.format(summaries=merged))