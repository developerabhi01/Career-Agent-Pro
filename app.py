import streamlit as st
import asyncio, threading, time, json, requests
from rag.retriever import SimpleRetriever

st.set_page_config(page_title="CareerAgent Pro", layout="wide")

# UI layout
left, right = st.columns([2,1])
with left:
    st.title("CareerAgent Pro — Multi-Agent Demo")
    user_resume = st.text_area("Paste resume text (or sample):", height=250)
    user_query = st.text_input("Ask your career question", value="Get me FAANG-ready as ML Engineer in 3 months")
    if st.button("Run Multi-Agent Flow"):
        st.session_state.run = True

with right:
    st.header("System")
    st.markdown("**MCP**: http://localhost:8001 | **A2A WS**: ws://localhost:8765")
    if st.button("Start Local Agents (register ws)"):
        # fire-and-forget start of agents via threads
        import subprocess
        st.info("Agents are started from separate terminals; registration happens automatically on WebSocket connect within agent scripts.")

# show logs area
if "log" not in st.session_state:
    st.session_state.log = []

def log(msg):
    st.session_state.log.insert(0, f"[{time.strftime('%X')}] {msg}")

# minimal orchestrator for demo (synchronous)
if st.session_state.get("run", False):
    st.session_state.run = False
    if not user_resume.strip():
        st.error("Paste a resume first (simple keywords will do).")
    else:
        log("LeadAgent: delegating resume parsing to ResumeAgent via A2A")
        # call MCP extract directly as quick demo (instead of full WS roundtrip)
        try:
            r = requests.post("http://localhost:8001/mcp/extract_skills", json={"resume_text": user_resume}, timeout=5).json()
        except Exception as e:
            r = {"skills": ["python","mlops"], "error": str(e)}
        log(f"MCP extract_skills -> {r.get('skills')}")
        # job matching locally using job_agent logic
        from agents.job_agent import JobAgent
        ja = JobAgent()
        matches = ja.match_jobs(r.get("skills", []))
        log(f"JobAgent found {len(matches)} matches")
        # RAG retrieval: show supporting docs
        retriever = SimpleRetriever(data_dir="data")
        retriever.load()
        docs = retriever.query(user_query, top_k=2)
        log(f"RAG retrieved {len(docs)} source(s)")
        # Compose final response
        final = {
            "summary": f"Recommended focus: {', '.join(r.get('skills',[]))} — Top match: {matches[0]['title']} at {matches[0]['company']}" if matches else "No direct matches",
            "plan": [
                "Month 1: Strengthen Python, ML fundamentals, system design basics",
                "Month 2: Hands-on projects: model infra + MLOps pipelines",
                "Month 3: Interview prep, mock interviews, system design rehearsal"
            ],
            "sources": docs
        }
        st.subheader("Final Synthesized Response")
        st.write(final)
        st.subheader("Agent + Protocol Logs")
        for l in st.session_state.log[:50]:
            st.write(l)
