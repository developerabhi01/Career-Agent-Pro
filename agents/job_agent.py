import json, requests, asyncio, websockets
from typing import List
A2A_WS = "ws://localhost:8765"

# Very small in-memory job DB for demo
JOB_DB = [
    {"title":"ML Engineer", "company":"Acme AI", "skills":["python","pytorch","mlops"]},
    {"title":"MLOps Engineer", "company":"DataScale", "skills":["docker","kubernetes","aws"]},
    {"title":"NLP Engineer", "company":"LangCorp", "skills":["nlp","transformers","pytorch"]}
]

class JobAgent:
    def __init__(self, agent_id="job-agent"):
        self.agent_id = agent_id

    async def register_and_listen(self):
        self.ws = await websockets.connect(A2A_WS)
        await self.ws.send(json.dumps({"register": self.agent_id}))
        async for message in self.ws:
            msg = json.loads(message)
            if msg.get("type") == "task_delegation":
                payload = msg.get("payload", {})
                skills = payload.get("skills", [])
                results = self.match_jobs(skills)
                resp = {
                    "protocol":"A2A/1.0",
                    "type":"task_result",
                    "taskId": msg.get("taskId"),
                    "from": self.agent_id,
                    "to": msg.get("from"),
                    "payload": {"matches": results},
                    "status":"complete"
                }
                await self.ws.send(json.dumps(resp))

    def match_jobs(self, skills: List[str]):
        scored = []
        for j in JOB_DB:
            score = len(set(j["skills"]).intersection(set(skills)))
            if score>0:
                scored.append({**j, "score": score})
        scored = sorted(scored, key=lambda x: -x["score"])
        return scored
