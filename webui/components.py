import streamlit as st

def header():
    st.title("📄 RAG Summarizer & Doc Chat")
    st.caption("Upload docs → Build index → Summarize or ask questions with citations")

def api_settings():
    st.sidebar.subheader("API Settings")
    base = st.sidebar.text_input("API Base URL", value="http://localhost:8000")
    topk = st.sidebar.number_input("Top-K", min_value=1, max_value=20, value=5)
    return base, topk