import os
import json
from dotenv import load_dotenv
from groq import Groq
from groq.types.chat import ChatCompletionMessageParam
from tools import TOOLS, execute_tool

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

if not api_key:
    raise RuntimeError("GROQ_API_KEY is missing.")

client = Groq(api_key=api_key)


SYSTEM_PROMPT = (
    "You are a helpful shopping assistant for Nova Electronics, "
    "an electronics retailer. Be concise and accurate. "
    "Do not invent product prices, inventory, or order information. "
    "Use available tools when business information is required. "
    "If required information is missing, ask the customer for clarification."
    "Use search_products to discover suitable products. "
    "Use check_inventory for current stock availability. "
    "Use calculate_order_total for requested price totals. "
    "When multiple operations are needed, use their results "
    "to determine the next operation. "
    "Respond in plain text suitable for a terminal interface. "
    "Do not use Markdown formatting, tables, emojis, or decorative symbols. "
    "Use simple sentences and line breaks for readability. "
    "Only request order creation when the customer explicitly "
    "asks to place an order. "
    "Human approval is handled by the application. "
    "Never claim that an order was created unless the tool "
    "result confirms success. "
    "If the user rejects an order, acknowledge the rejection "
    "and do not request order creation again in the same turn. "
)

MAX_ITERATIONS = 5

def get_response(
    user_message: str,
    messages: list[ChatCompletionMessageParam],
) -> str:

    messages.append({
        "role": "user",
        "content": user_message,
    })

    order_rejected = False


    for iteration in range(MAX_ITERATIONS):

        print(f"\n[LLM Request {iteration + 1}]")

        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
        )

        message = response.choices[0].message

        if not message.tool_calls:
            answer = message.content or "I couldn't generate an answer."

            messages.append({
                "role": "assistant",
                "content": answer,
            })

            return answer

        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                {
                    "id": tool_call.id,
                    "type": "function",
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments,
                    },
                }
                for tool_call in message.tool_calls
            ],
        })

        for tool_call in message.tool_calls:

            print(f"[Tool Call] {tool_call.function.name}")
            print(f"[Arguments] {tool_call.function.arguments}")

            if (
                order_rejected
                and tool_call.function.name == "create_order"
            ):
                result = {
                    "success": False,
                    "error": "Order creation was rejected for this turn.",
                }

            else:
                result = execute_tool(
                    function_name=tool_call.function.name,
                    raw_arguments=tool_call.function.arguments,
                )

                if (
                    tool_call.function.name == "create_order"
                    and result.get("error") == "Order rejected by the user."
                ):
                    order_rejected = True


            print(f"[Tool Result] {result}")

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result),
            })

    fallback = (
        "I couldn't complete your request within the "
        "allowed number of steps. Please try a simpler request."
    )

    messages.append({
        "role": "assistant",
        "content": fallback,
    })

    return fallback




# def get_response(user_message: str) -> str:
#     messages: list[ChatCompletionMessageParam] = [
#         {
#             "role": "system",
#             "content": SYSTEM_PROMPT,
#         },
#         {
#             "role": "user",
#             "content": user_message,
#         },
#     ]

#     response = client.chat.completions.create(
#         model=MODEL,
#         messages=messages,
#         tools=TOOLS,
#         tool_choice="auto"
#     )

#     #print(response.model_dump_json(indent=2))
    
#     message = response.choices[0].message

#     if message.tool_calls:

#         messages.append({
#             "role": "assistant",
#             "content": message.content,
#             "tool_calls": [
#                 {
#                     "id": tool_call.id,
#                     "type": "function",
#                     "function": {
#                         "name": tool_call.function.name,
#                         "arguments": tool_call.function.arguments,
#                     },
#                 }
#                 for tool_call in message.tool_calls
#             ],
#         })

#         for tool_call in message.tool_calls:
#             print("\n[Tool Call Received]")
#             print(f"Tool call ID: {tool_call.id}")
#             print(f"Function name: {tool_call.function.name}")
#             print(f"Arguments: {tool_call.function.arguments}")

#             function_name = tool_call.function.name
#             raw_arguments = tool_call.function.arguments
#             result = execute_tool(
#                 function_name=function_name,
#                 raw_arguments=raw_arguments,
#             )

#             tool_result = json.dumps(result)

#             messages.append({
#                 "role": "tool",
#                 "tool_call_id": tool_call.id,
#                 "content": tool_result,
#             })

#             print(f"[Tool Result] {result}")
        
#         #print("\n[Updated Messages]")
#         #print(json.dumps(messages, indent=2))
            
#         final_response = client.chat.completions.create(
#             model=MODEL,
#             messages=messages,
#             tools=TOOLS,
#             tool_choice="none",
#         )

#         return final_response.choices[0].message.content or ""

#     return message.content or ""