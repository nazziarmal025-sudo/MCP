import os
from dotenv import load_dotenv

from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace

load_dotenv()


def build_hf_chat_model() -> ChatHuggingFace:
    """
    Uses HuggingFaceEndpoint (hosted inference) wrapped with ChatHuggingFace.
    Make sure HUGGINGFACEHUB_API_TOKEN is set in env/.env if your provider needs it.
    """
    repo_id = os.getenv("HF_REPO_ID", "deepseek-ai/DeepSeek-R1-0528")

    llm = HuggingFaceEndpoint(
        repo_id=repo_id,
        task="text-generation",
        max_new_tokens=512,
        do_sample=False,
        provider="auto",
    )
    return ChatHuggingFace(llm=llm)


async def run_agent(prompt: str) -> str:
    """
    Streamlit-friendly: returns ONLY the final answer string.
    """
    if not prompt or not prompt.strip():
        raise ValueError("Prompt is empty.")

    model = build_hf_chat_model()

    host = os.getenv("MCP_HOST", "127.0.0.1")
    port = int(os.getenv("MCP_PORT", "8001"))
    mcp_url = f"http://{host}:{port}/mcp"

    client = MultiServerMCPClient(
        {
            "tavily": {
                "transport": "http",
                "url": mcp_url,
            }
        }
    )

    tools = await client.get_tools()
    agent = create_agent(model, tools)

    # Strong hint so the model actually uses the tool
    tool_hint = "You MUST use the web_search tool at least once.\n\n"
    result = await agent.ainvoke(
        {"messages": [{"role": "user", "content": tool_hint + prompt}]}
    )

    return result["messages"][-1].content


# Optional: still allow running from terminal for testing
if __name__ == "__main__":
    import asyncio

    test_prompt = (
        "Use web_search to find 5 reliable sources about 'FastAPI security best practices'. "
        "Then summarize the key recommendations in 6 bullet points."
    )
    print(asyncio.run(run_agent(test_prompt)))
