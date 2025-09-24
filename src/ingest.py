from __future__ import annotations
from pathlib import Path
from tqdm import tqdm
from .config import settings
from .loaders import load_any
from .textclean import normalize_ws
from .chunk import sliding_window_chunks
from .embed import embed_texts
from .indexer import build_faiss_index, save_faiss_index, DocStore
from .utils import ensure_dir

DATA_DIR = Path("data/sample")
OUT_DIR = Path("data/processed")

def main():
    ensure_dir(OUT_DIR)
    files = [p for p in DATA_DIR.rglob("*") if p.suffix.lower() in {".pdf", ".txt", ".md", ".docx"}]
    if not files:
        print("No documents found in data/sample")
        return

    all_chunks: list[str] = []
    ds = DocStore()

    for p in tqdm(files, desc="Ingesting"):
        raw = load_any(p)
        txt = normalize_ws(raw)
        doc_id = p.name
        chunks = sliding_window_chunks(txt, settings.CHUNK_SIZE, settings.CHUNK_OVERLAP, doc_id)
        for ch in chunks:
            ds.add({"doc_id": ch.doc_id, "chunk_id": ch.chunk_id, "text": ch.text})
            all_chunks.append(ch.text)

    print(f"Embedding {len(all_chunks)} chunks...")
    vecs = embed_texts(all_chunks)
    index = build_faiss_index(vecs)
    save_faiss_index(index, settings.FAISS_INDEX_PATH)
    ds.save(settings.DOCSTORE_PATH)
    print("Index built and saved.")

if __name__ == "__main__":
    main()