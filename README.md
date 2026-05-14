# CareerAgent Pro

**Multi-Agent RAG + Fine-tuned LLM + Fake MCP & A2A Protocols** — Minimal end-to-end demo that runs locally.

## Features
- Lead Agent, Resume Agent, Job Agent (A2A via WebSocket broker)
- MCP server (FastAPI) exposing `extract_skills` and `get_job_trends`
- Streamlit UI shows the flow, logs, and final synthesis
- Simple RAG (TF-IDF) over `data/*.txt` files
- One-command startup: `./start.sh`

## Quickstart (local)
1. Create virtualenv and install:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Fill `data/` with `.txt` knowledge files (or use the dataset you have).
3. Run:
   ```bash
   chmod +x start.sh
   ./start.sh
   ```
4. Open `http://localhost:8501`

## Next steps (recommended)
- Replace TF-IDF with FAISS + sentence-transformers for real RAG
- Merge your LoRA weights into a local HF/transformers model and call it from agents
- Replace the simple agents with CrewAI or another agent framework
- Add streaming A2A messages in the UI: enhance `app.py` to open a WebSocket client and display incoming JSON messages in real-time

## Credits
This repo is a minimal demo scaffold to showcase multi-agent orchestration, MCP-like tool calls, and A2A messaging for interviews and portfolio demos.
