import streamlit as st
import requests
from components import header, api_settings

header()
base, topk = api_settings()

st.header("1) Build Index")
st.write("Put your docs in `data/sample/` and run `python -m src.ingest` in a terminal.")
st.info("This UI keeps the app simple — use the terminal to rebuild the index.")

st.header("2) Summarize")
chunks = st.text_area("Paste text (or multiple chunks separated by blank lines) to summarize", height=200)
if st.button("Summarize") and chunks.strip():
    payload = {"chunks": [c for c in chunks.split("\n\n") if c.strip()]}
    try:
        r = requests.post(f"{base}/summarize", json=payload, timeout=120)
        r.raise_for_status()
        st.success(r.json().get("summary", ""))
    except Exception as e:
        st.error(str(e))

st.header("3) Chat over your Docs")
q = st.text_input("Ask a question about your uploaded docs")
if st.button("Ask") and q.strip():
    try:
        r = requests.post(f"{base}/chat", json={"question": q, "top_k": int(topk)}, timeout=120)
        r.raise_for_status()
        data = r.json()
        st.write(data.get("answer", ""))
        with st.expander("Citations & Matches"):
            for score, row in data.get("hits", []):
                st.write({"score": round(float(score), 3), **row})
    except Exception as e:
        st.error(str(e))