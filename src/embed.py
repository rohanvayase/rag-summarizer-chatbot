from sentence_transformers import SentenceTransformer
import numpy as np
from .config import settings

_model = None

def get_embedder():
    global _model
    if _model is None:
        _model = SentenceTransformer(settings.EMBED_MODEL)
    return _model

def embed_texts(texts: list[str]) -> np.ndarray:
    model = get_embedder()
    vecs = model.encode(texts, batch_size=32, normalize_embeddings=True, show_progress_bar=False)
    return np.array(vecs, dtype="float32")