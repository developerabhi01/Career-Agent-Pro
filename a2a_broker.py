import asyncio
import websockets
import json
from collections import defaultdict

# Keep track of connected agents: agent_id -> websocket
AGENTS = dict()
PORT = 8765

async def handler(ws, path):
    # First message expected: {"register": "agent_id"}
    register = await ws.recv()
    try:
        reg = json.loads(register)
        agent_id = reg.get("register", "unknown")
    except Exception:
        await ws.send(json.dumps({"error":"first message must be registration JSON"}))
        return

    AGENTS[agent_id] = ws
    print(f"[A2A] Agent registered: {agent_id} (total {len(AGENTS)})")
    try:
        async for message in ws:
            # message should be JSON A2A message with 'to' field
            try:
                msg = json.loads(message)
            except:
                await ws.send(json.dumps({"error":"invalid json"}))
                continue

            to = msg.get("to")
            print(f"[A2A] {agent_id} -> {to}: {msg.get('type')}")
            # route to recipient if connected
            if to in AGENTS:
                try:
                    await AGENTS[to].send(json.dumps(msg))
                except:
                    print(f"[A2A] Failed to deliver to {to}")
            else:
                # If not online, send ack back
                await ws.send(json.dumps({"status":"queued","to":to}))
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        if agent_id in AGENTS:
            del AGENTS[agent_id]
        print(f"[A2A] Agent disconnected: {agent_id}")

async def main():
    print(f"[A2A] Starting broker on ws://localhost:{PORT}")
    async with websockets.serve(handler, "0.0.0.0", PORT):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
