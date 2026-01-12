import os
from dotenv import load_dotenv
from fastmcp import FastMCP
from tavily import TavilyClient

load_dotenv()

mcp = FastMCP("TavilyWebSearch")


def _tavily_client() -> TavilyClient:
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        raise RuntimeError("TAVILY_API_KEY is missing. Add it to .env")
    return TavilyClient(api_key=api_key)


@mcp.tool()
def web_search(
    query: str,
    max_results: int = 5,
    include_raw_content: bool = False,
    topic: str = "general",
) -> dict:
    """
    Search the web using Tavily.

    Returns:
      - content: human-readable summary list of results
      - structuredContent: full Tavily JSON response (useful for RAG)
    """
    tavily = _tavily_client()
    resp = tavily.search(
        query=query,
        max_results=max_results,
        include_raw_content=include_raw_content,
        topic=topic,
    )

    results = resp.get("results", []) or []
    lines = []
    for i, r in enumerate(results, start=1):
        title = r.get("title", "(no title)")
        url = r.get("url", "")
        lines.append(f"{i}. {title} — {url}")

    text = "Top results:\n" + "\n".join(lines) if lines else "No results found."

    # FastMCP returns tool results; structured Content becomes an MCP structured tool payload.
    return {
        "content": text,
        "structuredContent": resp,
    }


if __name__ == "__main__":
    host = os.getenv("MCP_HOST", "127.0.0.1")
    port = int(os.getenv("MCP_PORT", "8001"))
    # Streamable HTTP MCP server
    mcp.run(transport="streamable-http", host=host, port=port)
