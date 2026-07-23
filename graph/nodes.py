import json

from memory import pending_approvals

from tools.ticket_tool import get_ticket_status
from tools.server_tool import check_server_health
from tools.refund_tool import calculate_refund
from tools.mcp_tool import external_search


def router_node(state):
    """
    Routes the request to the appropriate node.
    """

    message = state["user_message"].lower()

    print("ROUTER MESSAGE:", message)

    if "ticket" in message:
        state["route"] = "ticket"

    elif "server" in message:
        state["route"] = "server"

    elif "refund" in message:
        state["route"] = "refund"

    else:
        state["route"] = "mcp"

    print("SELECTED ROUTE:", state["route"])

    return state


def tool_node(state):
    """
    Handles ticket and server tools.
    """

    route = state["route"]
    message = state["user_message"]

    print("TOOL NODE ROUTE:", route)
    print("MESSAGE:", message)

    # -----------------
    # TICKET LOOKUP
    # -----------------

    if route == "ticket":

        ticket_id = next(
            (
                word
                for word in message.split()
                if word.upper().startswith("TCK-")
            ),
            None
        )

        print("EXTRACTED TICKET:", ticket_id)

        if not ticket_id:

            state["tool_result"] = {
                "error": "Ticket ID not found in request"
            }

            return state

        result = get_ticket_status.invoke(
            {
                "ticket_id": ticket_id
            }
        )

        print("TICKET RESULT:", result)

        state["tool_result"] = result

    # -----------------
    # SERVER LOOKUP
    # -----------------

    elif route == "server":

        server_name = message.split()[-1]

        print("EXTRACTED SERVER:", server_name)

        result = check_server_health.invoke(
            {
                "server_name": server_name
            }
        )

        print("SERVER RESULT:", result)

        state["tool_result"] = result

    return state


def approval_node(state):
    """
    Handles refund requests.
    Refunds above $100 require human approval.
    """

    message = state["user_message"]

    print("REFUND MESSAGE:", message)

    order_id = next(
        (
            word
            for word in message.split()
            if word.upper().startswith("ORD-")
        ),
        None
    )

    print("EXTRACTED ORDER:", order_id)

    if not order_id:

        state["tool_result"] = {
            "error": "Order ID not found"
        }

        return state

    with open("data/orders.json", "r") as f:
        orders = json.load(f)

    order = next(
        (
            item
            for item in orders
            if item["order_id"] == order_id
        ),
        None
    )

    print("ORDER FOUND:", order)

    if not order:

        state["tool_result"] = {
            "error": "Order not found"
        }

        return state

    if not order["refund_eligible"]:

        state["tool_result"] = {
            "error": "Order is not refund eligible"
        }

        return state

    amount = float(order["order_amount"])

    print("REFUND AMOUNT:", amount)

    # -----------------
    # HUMAN IN LOOP
    # -----------------

    if amount > 100:

        state["approval_required"] = True

        state["pending_order_id"] = order_id

        pending_approvals[
            state["session_id"]
        ] = state

        print(
            "ADDED TO PENDING APPROVALS:",
            state["session_id"]
        )

        state["tool_result"] = {
            "message": f"Refund {order_id} requires approval",
            "amount": amount
        }

        return state

    # -----------------
    # AUTO APPROVED
    # -----------------

    refund_result = calculate_refund.invoke(
        {
            "order_id": order_id
        }
    )

    print("AUTO REFUND RESULT:", refund_result)

    state["tool_result"] = refund_result

    return state


def mcp_node(state):
    """
    Handles MCP queries.
    """

    query = state["user_message"]

    print("MCP QUERY:", query)

    result = external_search.invoke(
        {
            "query": query
        }
    )

    print("MCP RESULT:", result)

    state["tool_result"] = result

    return state