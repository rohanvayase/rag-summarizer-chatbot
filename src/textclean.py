import re
WS_RE = re.compile(r"[ \t]+")

def normalize_ws(text: str) -> str:
    text = text.replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = WS_RE.sub(" ", text)
    return text.strip()