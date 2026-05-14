import json, requests, asyncio, websockets

A2A_WS = "ws://localhost:8765"
MCP_URL = "http://localhost:8001"

class ResumeAgent:
    def __init__(self, agent_id="resume-agent"):
        self.agent_id = agent_id

    async def register_and_listen(self):
        self.ws = await websockets.connect(A2A_WS)
        await self.ws.send(json.dumps({"register": self.agent_id}))
        async for message in self.ws:
            msg = json.loads(message)
            if msg.get("type") == "task_delegation":
                payload = msg.get("payload", {})
                resume_text = payload.get("resume_text","")
                result = self.handle_extract(resume_text)
                # send result back to 'from'
                resp = {
                    "protocol":"A2A/1.0",
                    "type":"task_result",
                    "taskId": msg.get("taskId"),
                    "from": self.agent_id,
                    "to": msg.get("from"),
                    "payload": result,
                    "status":"complete"
                }
                await self.ws.send(json.dumps(resp))

    def handle_extract(self, resume_text):
        # Use MCP tool to extract skills (fake)
        r = requests.post(f"{MCP_URL}/mcp/extract_skills", json={"resume_text": resume_text}, timeout=5)
        return {"skills": r.json().get("skills"), "source":"mcp"}
