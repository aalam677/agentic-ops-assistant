from langchain.tools import tool


@tool
def external_search(query: str):
    """
    Search information using an external MCP tool.
    This is currently a mock implementation.
    """

    return {
        "source": "MCP",
        "query": query,
        "result": f"External MCP response for '{query}'"
    }
