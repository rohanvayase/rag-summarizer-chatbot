from __future__ import annotations
from typing import List, Tuple
from .config import settings
from .indexer import load_faiss_index, DocStore
from .embed import embed_texts

class Retriever:
    def __init__(self):
        self.index = load_faiss_index(settings.FAISS_INDEX_PATH)
        self.ds = DocStore.load(settings.DOCSTORE_PATH)

    def ready(self) -> bool:
        return self.index is not None and len(self.ds.rows) > 0

    def topk(self, query: str, k: int | None = None) -> List[Tuple[float, dict]]:
        if not self.ready():
            return []
        k = k or settings.TOP_K
        qvec = embed_texts([query])
        D, I = self.index.search(qvec, k)
        hits: List[Tuple[float, dict]] = []
        for score, idx in zip(D[0].tolist(), I[0].tolist()):
            if idx == -1:
                continue
            row = self.ds.rows[idx]
            hits.append((float(score), row))
        return hits