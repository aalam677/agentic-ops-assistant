import json
from langchain.tools import tool


@tool
def get_ticket_status(ticket_id: str):
    """
    Get ticket information using ticket ID.
    Returns ticket status, priority, assignee, and metadata.
    """

    with open("data/tickets.json", "r") as f:
        tickets = json.load(f)

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return {
        "error": f"Ticket {ticket_id} not found"
    }