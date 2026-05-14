from fastapi import FastAPI
from pydantic import BaseModel
import time

app = FastAPI(title="Fake MCP Server (CareerAgent Pro)")

class JobTrendRequest(BaseModel):
    industry: str

class ExtractSkillsRequest(BaseModel):
    resume_text: str

@app.post("/mcp/get_job_trends")
def get_job_trends(req: JobTrendRequest):
    # Fake realistic response
    return {
        "industry": req.industry,
        "top_skills": ["python", "mlops", "cloud", "distributed-systems"],
        "advice": f"Top hiring roles in {req.industry} include ML Engineer and MLOps Engineer.",
        "timestamp": time.time()
    }

@app.post("/mcp/extract_skills")
def extract_skills(req: ExtractSkillsRequest):
    # Very simple heuristic skill extractor (demo)
    text = req.resume_text.lower()
    skills = []
    keywords = ["python","docker","kubernetes","pytorch","tensorflow","sql","aws","gcp","spark","nlp","mlops","rest api"]
    for k in keywords:
        if k in text:
            skills.append(k)
    if not skills:
        skills = ["communication","problem solving"]  # fallback
    return {"skills": skills, "confidence": 0.8, "len_text": len(text)}
