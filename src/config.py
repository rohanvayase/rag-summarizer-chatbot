from dataclasses import dataclass
import os
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

@dataclass
class Settings:
    LLM_PROVIDER: str = os.getenv("LLM_PROVIDER", "hf")
    OPENAI_API_KEY: str | None = os.getenv("OPENAI_API_KEY") or None
    HF_MODEL_ID: str = os.getenv("HF_MODEL_ID", "TinyLlama/TinyLlama-1.1B-Chat-v1.0")
    EMBED_MODEL: str = os.getenv("EMBED_MODEL", "sentence-transformers/all-MiniLM-L6-v2")
    MAX_INPUT_TOKENS: int = int(os.getenv("MAX_INPUT_TOKENS", "6000"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.2"))
    TOP_K: int = int(os.getenv("TOP_K", "5"))
    CHUNK_SIZE: int = int(os.getenv("CHUNK_SIZE", "1200"))
    CHUNK_OVERLAP: int = int(os.getenv("CHUNK_OVERLAP", "250"))
    FAISS_INDEX_PATH: str = os.getenv("FAISS_INDEX_PATH", "data/processed/index.faiss")
    DOCSTORE_PATH: str = os.getenv("DOCSTORE_PATH", "data/processed/docstore.jsonl")

settings = Settings()