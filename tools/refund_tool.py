import json
from langchain.tools import tool


@tool
def calculate_refund(order_id: str):
    """
    Calculate refund eligibility and refund amount for an order.
    Returns refund information if the order is eligible.
    """

    with open("data/orders.json", "r") as f:
        orders = json.load(f)

    for order in orders:

        if order["order_id"] == order_id:

            if not order["refund_eligible"]:

                return {
                    "success": False,
                    "message": "Order is not eligible for refund"
                }

            return {
                "success": True,
                "order_id": order_id,
                "refund_amount": order["order_amount"],
                "message": "Refund approved"
            }

    return {
        "success": False,
        "message": "Order not found"
    }