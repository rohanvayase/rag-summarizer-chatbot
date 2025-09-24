from __future__ import annotations
from functools import lru_cache
import torch
from .config import settings

# ---- Device: prefer Apple MPS, then CUDA, else CPU ----
if torch.backends.mps.is_available():
    DEVICE = torch.device("mps")
elif torch.cuda.is_available():
    DEVICE = torch.device("cuda")
else:
    DEVICE = torch.device("cpu")

DTYPE = torch.float16 if DEVICE.type in {"cuda", "mps"} else torch.float32

# ---- OpenAI backend ----
def _gen_openai(prompt: str) -> str:
    import httpx
    if not settings.OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY not set")
    headers = {
        "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are a concise, accurate assistant."},
            {"role": "user", "content": prompt},
        ],
        "temperature": settings.TEMPERATURE,
        "max_tokens": 700,
    }
    r = httpx.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"].strip()

# ---- Hugging Face (local) backend ----
@lru_cache(maxsize=1)
def _hf_load():
    from transformers import AutoModelForCausalLM, AutoTokenizer
    model_id = settings.HF_MODEL_ID
    tok = AutoTokenizer.from_pretrained(model_id)
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        torch_dtype=DTYPE,
        device_map=None,  # move manually
    )
    model = model.to(DEVICE)
    return tok, model

def _gen_hf(prompt: str) -> str:
    tok, model = _hf_load()
    inputs = tok(prompt, return_tensors="pt").to(DEVICE)
    with torch.no_grad():
        out = model.generate(
            **inputs,
            max_new_tokens=512,
            do_sample=True,
            temperature=float(settings.TEMPERATURE),
        )
    return tok.decode(out[0], skip_special_tokens=True)

def generate(prompt: str) -> str:
    if settings.LLM_PROVIDER.lower() == "openai":
        return _gen_openai(prompt)
    return _gen_hf(prompt)