#!/bin/bash
set -e

# Start MCP Server (FastAPI)
echo "[start.sh] Starting MCP Server on port 8001..."
uvicorn mcp_server:app --host 0.0.0.0 --port 8001 --reload &

# Give it a moment
sleep 2

# Start A2A WebSocket Broker
echo "[start.sh] Starting A2A Broker on ws://localhost:8765..."
python a2a_broker.py &

sleep 2

# Launch Streamlit UI
echo "[start.sh] Launching Streamlit app on port 8501..."
streamlit run app.py --server.port 8501
