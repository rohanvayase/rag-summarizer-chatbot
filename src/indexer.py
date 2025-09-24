from __future__ import annotations
from pathlib import Path
import json
import faiss
import numpy as np
from .config import settings
from .embed import embed_texts

class DocStore:
    def __init__(self):
        self.rows: list[dict] = []

    def add(self, row: dict):
        self.rows.append(row)

    def save(self, path: str):
        with open(path, "w", encoding="utf-8") as f:
            for r in self.rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")

    @staticmethod
    def load(path: str) -> "DocStore":
        ds = DocStore()
        p = Path(path)
        if not p.exists():
            return ds
        with p.open("r", encoding="utf-8") as f:
            for line in f:
                ds.rows.append(json.loads(line))
        return ds

def build_faiss_index(embeddings: np.ndarray):
    d = embeddings.shape[1]
    index = faiss.IndexFlatIP(d)
    index.add(embeddings)
    return index

def save_faiss_index(index, path: str):
    faiss.write_index(index, path)

def load_faiss_index(path: str):
    p = Path(path)
    if not p.exists():
        return None
    return faiss.read_index(path)