from groq.types.chat import ChatCompletionToolParam
from store import (
    check_inventory,
    search_products,
    calculate_order_total,
    create_order,
)

import json

TOOLS: list[ChatCompletionToolParam] = [
    {
        "type": "function",
        "function": {
            "name": "check_inventory",
            "description": (
                "Check the current stock availability of a product "
                "using its unique product ID."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "product_id": {
                        "type": "string",
                        "description": (
                            "The unique product ID, for example HP-101."
                        ),
                    },
                },
                "required": ["product_id"],
                "additionalProperties": False,
            },
        },
    },
    {
    "type": "function",
    "function": {
        "name": "search_products",
        "description": (
            "Find products matching the customer's category, "
            "budget, and desired features. "
            "Results are sorted by price from lowest to highest. "
            "Use check_inventory to retrieve current stock."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "category": {
                    "type": "string",
                    "enum": [
                        "headphones",
                        "laptops",
                        "smartphones",
                        "monitors",
                        "accessories",
                    ],
                    "description": "Product category.",
                },
                "max_price": {
                    "type": "integer",
                    "minimum": 0,
                    "description": "Maximum price in INR per unit.",
                },
                "features": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "Features the product must support.",
                },
            },
            "additionalProperties": False,
        },
    },
},
{
    "type": "function",
    "function": {
        "name": "calculate_order_total",
        "description": (
            "Calculate the total price for a requested quantity "
            "of a specific product using its current catalogue price. "
            "This does not create an order or reserve stock."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "Unique product ID, such as HP-101.",
                },
                "quantity": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "Number of units requested.",
                },
            },
            "required": ["product_id", "quantity"],
            "additionalProperties": False,
        },
    },
},

{
    "type": "function",
    "function": {
        "name": "create_order",
        "description": (
            "Create a simulated customer order for a specific "
            "product and quantity. This changes inventory. "
            "Use only when the customer explicitly requests "
            "to place an order. The application handles human approval."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "product_id": {
                    "type": "string",
                    "description": "Unique product ID.",
                },
                "quantity": {
                    "type": "integer",
                    "minimum": 1,
                    "description": "Number of units to order.",
                },
            },
            "required": ["product_id", "quantity"],
            "additionalProperties": False,
        },
    },
},


]

TOOL_REGISTRY = {
    "check_inventory": check_inventory,
    "search_products": search_products,
    "calculate_order_total": calculate_order_total,
    "create_order": create_order,
}

def request_order_approval(
    product_id: str,
    quantity: int,
) -> dict:

    inventory = check_inventory(product_id)

    if not inventory["success"]:
        return inventory

    if inventory["stock"] < quantity:
        return {
            "success": False,
            "error": "Insufficient stock.",
            "available_stock": inventory["stock"],
        }

    order_total = calculate_order_total(
        product_id,
        quantity,
    )

    if not order_total["success"]:
        return order_total

    print("\n[Human Approval Required]")
    print(f"Product: {order_total['product_name']}")
    print(f"Product ID: {product_id}")
    print(f"Quantity: {quantity}")
    print(f"Available stock: {inventory['stock']}")
    print(f"Unit price: ₹{order_total['unit_price']:,}")
    print(f"Total price: ₹{order_total['total_price']:,}")

    approval = input("\nConfirm order? (y/n): ").strip().lower()

    if approval != "y":
        return {
            "success": False,
            "error": "Order rejected by the user.",
        }

    return {
        "success": True,
    }



def execute_tool(
    function_name: str,
    raw_arguments: str,
) -> dict:

        function_to_call = TOOL_REGISTRY.get(function_name)

        if function_to_call is None:
            return {
                "success": False,
                "error": f"Unknown tool: {function_name}",
            }

        try:
            arguments = json.loads(raw_arguments)
        except json.JSONDecodeError:
            return {
                "success": False,
                "error": "Tool arguments contain invalid JSON.",
            }

        if not isinstance(arguments, dict):
            return {
                "success": False,
                "error": "Tool arguments must be a JSON object.",
            }

        if function_name == "create_order":

            approval_result = request_order_approval(**arguments)

            if not approval_result["success"]:
                return approval_result

        try:
            return function_to_call(**arguments)
        except TypeError:
            return {
                "success": False,
                "error": "Invalid arguments provided to the tool.",
            }