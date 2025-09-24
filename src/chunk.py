from __future__ import annotations
from dataclasses import dataclass

@dataclass
class Chunk:
    doc_id: str
    chunk_id: int
    text: str

def sliding_window_chunks(text: str, size: int, overlap: int, doc_id: str) -> list[Chunk]:
    chunks: list[Chunk] = []
    start = 0
    end = len(text)
    cid = 0
    step = max(1, size - overlap)
    while start < end:
        ctext = text[start: min(start + size, end)]
        chunks.append(Chunk(doc_id=doc_id, chunk_id=cid, text=ctext))
        cid += 1
        if start + size >= end:
            break
        start += step
    return chunks