import json, requests, asyncio, websockets
from typing import Dict, Any

A2A_WS = "ws://localhost:8765"
MCP_URL = "http://localhost:8001"

class LeadAgent:
    def __init__(self, agent_id="lead-agent"):
        self.agent_id = agent_id

    async def register(self):
        self.ws = await websockets.connect(A2A_WS)
        await self.ws.send(json.dumps({"register": self.agent_id}))

    async def delegate_resume(self, user_resume_text, task_id="task-1"):
        # Create A2A message to resume-agent
        msg = {
            "protocol":"A2A/1.0",
            "type":"task_delegation",
            "taskId": task_id,
            "from": self.agent_id,
            "to": "resume-agent",
            "payload": {"resume_text": user_resume_text},
            "status":"delegated"
        }
        await self.ws.send(json.dumps(msg))
        # Wait for response (simple blocking wait for demo)
        while True:
            data = await self.ws.recv()
            j = json.loads(data)
            if j.get("type") == "task_result" and j.get("taskId") == task_id:
                return j["payload"]

    def call_mcp_get_job_trends(self, industry="ai"):
        r = requests.post(f"{MCP_URL}/mcp/get_job_trends", json={"industry": industry}, timeout=5)
        return r.json()
