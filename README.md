📄 AI-Powered Document Summarizer & RAG Chatbot

An end-to-end Retrieval-Augmented Generation (RAG) system that lets you upload documents (PDF, DOCX, TXT), build an embeddings index, and:
	•	🔹 Generate abstractive summaries of single or multiple documents
	•	🔹 Chat over your documents with source-grounded answers & citations
	•	🔹 Run a FastAPI backend + Streamlit web UI
	•	🔹 Use either OpenAI models or free Hugging Face models locally
	•	🔹 Store embeddings in a FAISS vector database

⸻

🚀 Features
	•	Document ingestion pipeline: cleaning → chunking → embeddings → FAISS index
	•	Map-Reduce summarization across long documents
	•	RAG-based chatbot that cites source chunks ([doc_id:chunk_id])
	•	Web interface built with Streamlit
	•	REST API endpoints with FastAPI
	•	Works on macOS (Apple Silicon), Linux, or Windows

⸻

📂 Project Structure

rag-summarizer-chatbot/
├── README.md
├── .env.example
├── requirements.txt
├── docker-compose.yml
├── Dockerfile
├── data/
│   ├── sample/         # place input documents here
│   └── processed/      # auto-generated index + docstore
├── src/                # backend (FastAPI + pipeline)
│   ├── config.py
│   ├── loaders.py
│   ├── textclean.py
│   ├── chunk.py
│   ├── embed.py
│   ├── indexer.py
│   ├── retriever.py
│   ├── summarizer.py
│   ├── llm.py
│   ├── router_summarize.py
│   ├── router_chat.py
│   ├── server.py
│   └── utils.py
└── webui/              # frontend (Streamlit)
    ├── app.py
    └── components.py


⚙️ Setup & Installation

1. Clone the repo
    git clone https://github.com/<your-username>/rag-summarizer-chatbot.git
    cd rag-summarizer-chatbot
2. Create virtual environment
    python3 -m venv .venv
    source .venv/bin/activate
3. Install dependencies
    pip install --upgrade pip
    pip install -r requirements.txt
4. Configure environment variables
    cp .env.example .env

    For local Hugging Face (default):
        LLM_PROVIDER=hf
        HF_MODEL_ID=TinyLlama/TinyLlama-1.1B-Chat-v1.0
    For OpenAI:
        LLM_PROVIDER=openai
        OPENAI_API_KEY=sk-xxxxxx



📑 Usage

1. Add documents
    Place .pdf, .txt, or .docx files inside:
        data/sample/
2. Build the FAISS index
    python -m src.ingest
3. Start the API
    python -m uvicorn src.server:app --reload --port 8000
    API docs available at http://localhost:8000/docs.
4. Start the Streamlit UI
    python -m streamlit run webui/app.py
Then open http://localhost:8501.




📝 Tech Stack
	•	Python 3.10+
	•	FastAPI for backend APIs
	•	Streamlit for web UI
	•	Sentence-Transformers for embeddings
	•	FAISS for vector search
	•	Transformers / OpenAI API for LLM responses

⸻

📖 License

MIT License – feel free to use, modify, and share.