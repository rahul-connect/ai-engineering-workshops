# Nova Electronics — AI Shopping Assistant

**Workshop 01 — AI Function Calling & Tool Calling: Build AI That Takes Action**

Nova Electronics is a terminal-based AI shopping assistant that demonstrates how Large Language Models (LLMs) can interact with application data, execute business functions, and perform controlled actions using tool calling.

Instead of simply generating text, the AI assistant can discover products, check inventory, calculate order totals, and create orders with human approval.

This project is built from scratch using Python and the Groq API, without relying on AI agent frameworks.

## Features

- Natural language product discovery
- Real-time inventory checking against application data
- Accurate order total calculations using Python functions
- Multiple tool calls within a single user interaction
- Continuous conversation with context
- Automated tool selection and execution
- Tool validation and error handling
- Human-in-the-Loop order confirmation
- Simulated order creation and inventory updates
- Terminal-based conversational interface

## Concepts Covered

- Limitations of traditional LLMs
- Function Calling vs. Tool Calling
- Tool definitions and JSON Schema
- Tool selection and dispatching
- Tool call arguments and responses
- Injecting tool results into conversation history
- Multi-step tool calling
- Continuous conversation management
- Tool execution loops and termination conditions
- Human-in-the-Loop (HITL)
- Foundations of AI agents

## Available Tools

| Tool | Description |
|---|---|
| `search_products` | Discover products from the store's catalogue. |
| `check_inventory` | Check the current stock of a product. |
| `calculate_order_total` | Calculate the total price for a product and quantity. |
| `create_order` | Create an order after receiving human approval. |

## How It Works

1. The user sends a request to the AI assistant.
2. The LLM determines whether a tool is required.
3. The LLM returns a tool call containing the function name and arguments.
4. The Python application validates and executes the requested function.
5. The tool result is sent back to the LLM.
6. The LLM either requests another tool or generates a final response.
7. For order creation, explicit human approval is required before execution.

This allows the assistant to interact with application data and execute actions rather than relying entirely on its generated knowledge.

## Tech Stack

- Python
- Groq API
- Groq Python SDK
- python-dotenv
- JSON Schema
- uv — Python package and project manager

## Project Structure

```text
nova-electronics/
├── .env.example
├── .gitignore
├── .python-version
├── assistant.py
├── main.py
├── store.py
├── tools.py
├── pyproject.toml
├── uv.lock
└── README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Application entry point and terminal interaction. |
| `assistant.py` | LLM integration, conversation management, and tool orchestration. |
| `store.py` | Product catalogue, inventory, orders, and business logic. |
| `tools.py` | Tool definitions and tool execution integration. |
| `.env.example` | Environment variable configuration template. |
| `pyproject.toml` | Project configuration and dependencies. |
| `uv.lock` | Locked project dependencies for reproducible setup. |

## Prerequisites

Before getting started, make sure you have:

- Basic knowledge of Python
- Python 3.11 or above
- uv installed
- VS Code or your preferred code editor
- A Groq API key

Useful links:

- [Install Python](https://www.python.org/downloads/)
- [Install uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Get a Groq API Key](https://console.groq.com/keys)

## Getting Started

### 1. Navigate to the project directory

After cloning or downloading the repository:

```bash
cd nova-electronics
```

### 2. Install dependencies

```bash
uv sync
```

This will create the virtual environment and install the required project dependencies.

### 3. Configure environment variables

Create a `.env` file in the project directory using `.env.example` as a reference.

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
```

Replace `your_groq_api_key_here` with your own Groq API key.

Never commit your `.env` file or expose your API key publicly.

### 4. Run the application

```bash
uv run main.py
```

You can now start interacting with the AI shopping assistant directly from your terminal.

## Example Prompts

Try asking the assistant:

- What products do you have?
- Show me some headphones.
- Is HP-101 currently in stock?
- How much would three units cost?
- I would like to order three units of HP-101.
- How many units are remaining now?

You can also ask follow-up questions without repeating the entire context.

## Human-in-the-Loop

Order creation is a controlled action that requires explicit human approval.

When the LLM requests order creation, the application asks the user for confirmation:

```text
Confirm order? (y/n):
```

The order is executed only after approval. If the user declines, the order is not created.

This demonstrates an important AI engineering principle:

**The LLM requests an action, but the application controls whether and how that action is executed.**

## Project Scope

This project is intentionally designed to focus on the fundamentals of AI tool calling and agentic workflows.

The product catalogue, inventory, and orders are stored in memory. No external database, payment gateway, or frontend framework is required.

Application state is reset when the program restarts.

## Learning Outcomes

By completing this project, you will understand how to move beyond basic LLM-powered chatbots and build AI applications that can interact with business logic, access application data, execute tools, and perform controlled actions.

---

Built as part of the **AI Engineering Lab — Hands-on Workshop Series**.

Instructor: Rahul Agarwal