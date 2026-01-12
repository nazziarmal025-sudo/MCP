# MCP Tavily Web Search + Hugging Face Agent (Streamlit)

This project demonstrates how to:
- Build an **MCP server** (FastMCP) that exposes **Tavily web search** as a tool
- Connect a **Hugging Face model** (via `langchain-huggingface`) to MCP tools using `langchain-mcp-adapters`
- Provide a simple **Streamlit UI** to enter a prompt and display the agent output

## Architecture

Streamlit UI  
→ LangChain Agent (Hugging Face model)  
→ MCP Client (`MultiServerMCPClient`)  
→ MCP Server (FastMCP)  
→ Tavily Web Search API

## Project Files

- `mcp_server.py` — MCP server exposing `web_search` tool (Tavily)
- `client_agent.py` — Hugging Face model + MCP client + `run_agent(prompt)` function
- `streamlit_app.py` — Streamlit UI that calls `run_agent()`
- `requirements.txt` — Python dependencies

## Prerequisites

- Python 3.10+
- Tavily API key
- (Optional) Hugging Face token (some providers/models require it)

## Setup

### 1) Create & activate a virtual environment

**Windows (PowerShell)**

py -m venv .venv

.\.venv\Scripts\Activate.ps1

pip install -r requirements.txt


# .env 
TAVILY_API_KEY=your_tavily_key_here

MCP_HOST=127.0.0.1

MCP_PORT=8001

# optional

HUGGINGFACEHUB_API_TOKEN=hf_xxx

HF_REPO_ID=xxxxxxxxxxxxxxxxxxx


**Terminal 1 — Start the MCP server**

python mcp_server.py

**Terminal 2 — Start Streamlit UI**

streamlit run streamlit_app.py
