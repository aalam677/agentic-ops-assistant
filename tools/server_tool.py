import json
from langchain.tools import tool


@tool
def check_server_health(server_name: str):
    """
    Check the health status of a server.
    Returns CPU, memory, disk utilization, uptime, and overall status.
    """

    with open("data/servers.json", "r") as f:
        servers = json.load(f)

    for server in servers:
        if server["server_name"] == server_name:
            return server

    return {
        "error": f"Server {server_name} not found"
    }