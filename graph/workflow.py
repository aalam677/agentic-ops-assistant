from langgraph.graph import (
    StateGraph,
    END
)

from graph.state import AgentState

from graph.nodes import (
    router_node,
    tool_node,
    approval_node,
    mcp_node
)

builder = StateGraph(
    AgentState
)

builder.add_node(
    "router",
    router_node
)

builder.add_node(
    "tool",
    tool_node
)

builder.add_node(
    "approval",
    approval_node
)

builder.add_node(
    "mcp",
    mcp_node
)

builder.set_entry_point(
    "router"
)


def route(state):

    if state["route"] == "refund":
        return "approval"

    if state["route"] == "mcp":
        return "mcp"

    return "tool"


builder.add_conditional_edges(
    "router",
    route,
    {
        "tool": "tool",
        "approval": "approval",
        "mcp": "mcp"
    }
)

builder.add_edge("tool", END)
builder.add_edge("approval", END)
builder.add_edge("mcp", END)

graph = builder.compile()