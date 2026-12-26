# RAG from Scratch: Build AI That Uses Your Knowledge

A hands-on AI engineering project that demonstrates how to build a complete Retrieval-Augmented Generation (RAG) application from scratch using Python, without relying on RAG frameworks or dedicated vector databases.

This project was developed as part of a live workshop conducted by **AI Engineering Lab**.

## Overview

Large Language Models (LLMs) are trained on vast amounts of information, but they do not automatically have access to private documents, internal company policies or application-specific knowledge.

Retrieval-Augmented Generation addresses this limitation by retrieving relevant information from an external knowledge base and providing it to a language model as additional context during answer generation.

This project demonstrates the fundamental mechanics of RAG by implementing each component of the pipeline ourselves.

## What Are We Building?

We are building **TechDesk**, an AI-powered, terminal-based technical support assistant for a fictional software company.

The assistant can answer questions about:

- Product installation and system requirements
- Technical troubleshooting
- Application error codes
- Account management
- Subscription policies
- Refund eligibility and store credit

Instead of relying solely on the language model's existing knowledge, the application retrieves relevant information from TechDesk's documentation and uses it to generate grounded answers.

## What You Will Learn

- Why language models need external knowledge
- How Retrieval-Augmented Generation works
- Document ingestion and question-answering pipelines
- Loading and processing Markdown documents
- Fixed-size document chunking
- Generating document and query embeddings
- Understanding embedding dimensions
- Persisting embeddings and metadata in JSON
- Calculating cosine similarity using NumPy
- Implementing semantic search
- Ranking and Top-K retrieval
- Context augmentation
- Generating answers using the Responses API
- Understanding the limitations of basic RAG systems

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application and retrieval logic |
| uv | Project and dependency management |
| Google Gen AI SDK | Embedding generation |
| Gemini Embedding (`gemini-embedding-001`) | Document and query embeddings |
| OpenAI Python SDK | LLM API integration |
| Groq | Language model inference |
| GPT-OSS 120B | Natural-language answer generation |
| Responses API | Communication with the language model |
| NumPy | Vector similarity calculations |
| python-dotenv | Environment configuration |
| JSON | Persistent knowledge storage |
| Markdown | Source knowledge documents |

No LangChain, LlamaIndex or external vector database is required.

## Application Architecture

The application is divided into two independent pipelines.

### 1. Document Ingestion Pipeline

The ingestion pipeline prepares and stores the knowledge base for retrieval.

```mermaid
flowchart LR
    A[Markdown Documents] --> B[Document Loading]
    B --> C[Fixed-Size Chunking]
    C --> D[Gemini Embedding Model]
    D --> E[Persistent Knowledge Index]
```

During ingestion, the application:

1. Loads Markdown documents from the `knowledge/` directory.
2. Splits each document into chunks of up to 100 words.
3. Assigns a unique identifier to each chunk.
4. Generates 768-dimensional document embeddings.
5. Stores the chunks, embeddings and source metadata in `data/index.json`.

The ingestion pipeline only needs to be run when building or rebuilding the knowledge index.

### 2. Question-Answering Pipeline

The question-answering pipeline retrieves relevant information and generates an answer for each customer question.

```mermaid
flowchart TD
    A[Customer Question] --> B[Generate Query Embedding]
    B --> C[Cosine Similarity]
    D[(Stored Knowledge Index)] --> C
    C --> E[Rank and Select Top-K Chunks]
    E --> F[Construct Retrieved Context]
    A --> G[Augmented LLM Request]
    F --> G
    G --> H[LLM via Groq]
    H --> I[Final Answer]
```

For every customer question, the application:

1. Generates a query embedding.
2. Compares it against stored document embeddings using cosine similarity.
3. Ranks the document chunks by their similarity scores.
4. Retrieves the three highest-scoring chunks.
5. Constructs a context string from the retrieved information.
6. Sends the context and the original question to the language model.
7. Displays the generated answer in the terminal.

Document embeddings are reused rather than regenerated for every question.

## Project Structure

```text
techdesk-rag/
├── knowledge/
│   ├── account_management.md
│   ├── error_codes.md
│   ├── getting_started.md
│   ├── installation.md
│   ├── refund_policy.md
│   ├── subscription_policy.md
│   └── troubleshooting.md
├── data/
│   └── index.json
├── .env.example
├── .gitignore
├── embeddings.py
├── ingest.py
├── rag.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

The `data/` directory and `index.json` file are generated automatically when the ingestion pipeline is executed.

### File Responsibilities

| File | Responsibility |
|---|---|
| `embeddings.py` | Generate document and query embeddings using Google's embedding API |
| `ingest.py` | Load documents, create chunks and build the persistent knowledge index |
| `rag.py` | Load the index, perform similarity search, retrieve chunks, construct context and generate answers |
| `main.py` | Provide the interactive terminal-based application |
| `knowledge/` | Contains TechDesk's fictional business and technical documentation |
| `data/index.json` | Stores document chunks, metadata and embeddings |

## Prerequisites

This project is beginner-friendly for developers entering AI engineering but assumes basic programming knowledge.

You should be familiar with:

- Basic Python syntax
- Functions, lists and dictionaries
- Loops and conditional statements
- Environment variables
- Basic terminal or command-line usage

A basic understanding of Large Language Models and APIs is helpful.

### Required Setup

- [Python](https://www.python.org/downloads/) — use the version required by `pyproject.toml`
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Visual Studio Code](https://code.visualstudio.com/) or your preferred code editor
- [Google Gemini API Key](https://aistudio.google.com/app/apikey)
- [Groq API Key](https://console.groq.com/keys)
- An active internet connection

## Getting Started

### 1. Clone the repository

Clone this repository using GitHub's Code button and navigate to the project directory.

### 2. Install dependencies

```bash
uv sync
```

This installs the project dependencies defined in `pyproject.toml` and `uv.lock`.

### 3. Configure environment variables

Create a `.env` file in the root directory by copying `.env.example`.

On macOS or Linux:

```bash
cp .env.example .env
```

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Update the `.env` file with your API keys:

```env
GOOGLE_API_KEY=your_google_api_key
EMBEDDING_MODEL=gemini-embedding-001
EMBEDDING_DIMENSIONS=768

GROQ_API_KEY=your_groq_api_key
GROQ_BASE_URL=https://api.groq.com/openai/v1
GROQ_MODEL_NAME=openai/gpt-oss-120b
```

Never commit your actual API keys to version control.

### 4. Build the knowledge index

Run the document ingestion pipeline:

```bash
uv run ingest.py
```

This command loads the documents, creates chunks, generates embeddings and saves the resulting knowledge index to:

```text
data/index.json
```

You do not need to execute this command every time you start the application.

Rebuild the knowledge index whenever:

- The knowledge documents are added, removed or modified.
- The chunking strategy or chunk size changes.
- The embedding model changes.
- The embedding dimensions change.

### 5. Start the application

```bash
uv run main.py
```

You can now interact with the TechDesk AI Support Assistant directly from your terminal.

## Example Interaction

```text
TechDesk AI Support Assistant
Type 'exit' to close the application.

You: Can I request a refund after 45 days?

Assistant: Standard monetary refunds are not available after 30 days
from the original subscription purchase. However, you may be eligible
for TechDesk store credit under limited circumstances.

You: How long is my password reset link valid?

Assistant: Your password reset link remains valid for 30 minutes
and can only be used once.

You: exit

Thank you for using TechDesk Support.
```

The example answers are illustrative. Actual generated responses and retrieved chunks may vary.

## Try These Questions

### Business and subscription policies

- Can I request a refund after 45 days?
- How long does it take to process an approved refund?
- How many computers can I activate with a Professional subscription?

### Technical support

- What does error ERR-1042 mean?
- The setup process gets stuck. What should I do?
- How can I fix a corrupted installation package?

### Account management

- How can I reset my password?
- How long is a password reset link valid?
- Can I deactivate an unused computer?

### Questions outside the knowledge base

- What is the capital of Japan?
- Does TechDesk offer cryptocurrency payments?

The assistant is instructed to acknowledge when the retrieved documentation does not contain sufficient information to answer a question.

## Design Decisions

This project deliberately prioritizes understanding the fundamentals of RAG over production-level complexity.

| Component | Implementation |
|---|---|
| Knowledge source | Local Markdown documents |
| Chunking | Fixed-size, 100 words |
| Embedding dimensions | 768 |
| Knowledge storage | Local JSON file |
| Similarity metric | Cosine similarity |
| Search strategy | Exhaustive vector search |
| Retrieval | Top-K, with K = 3 |
| Context construction | Formatted retrieved document chunks |
| Answer generation | Responses API |
| User interface | Interactive terminal |

These configuration choices are suitable starting points for this educational project rather than universal recommendations for every RAG application.

## Current Limitations

This project implements a foundational RAG architecture and is not intended to be a production-ready system.

Some of its current limitations include:

- Fixed-size chunking can split sentences and paragraphs across chunks.
- Small or incomplete chunks can receive high similarity scores.
- Exhaustive vector search becomes less efficient as the knowledge base grows.
- Top-K retrieval does not guarantee that the retrieved chunks contain the answer.
- No hybrid search or reranking is implemented.
- No conversational memory is maintained between questions.
- Prompt-based grounding does not completely eliminate hallucinations.
- No automated retrieval or answer evaluation is implemented.
- External embedding and language model APIs are required.

The document text is sent to Google's embedding API during ingestion. Customer questions are sent to the embedding API, and retrieved context and questions are sent to Groq during answer generation. Avoid processing sensitive information without reviewing the relevant providers' data-handling policies.

## Possible Improvements

The project can be extended with more advanced AI engineering techniques, including:

- Overlapping and recursive chunking
- Document structure-aware chunking
- Semantic chunking
- PostgreSQL with pgvector
- Vector indexing and metadata filtering
- Lexical and full-text search
- Hybrid retrieval
- Reciprocal Rank Fusion (RRF)
- Cross-encoder reranking
- Query transformation
- Source citations
- Improved abstention mechanisms
- Conversational RAG
- Retrieval and generation evaluation

These topics can help transform a basic RAG application into a more scalable and reliable system.

## Experiment on Your Own

To deepen your understanding of RAG, try:

1. Changing the chunk size and rebuilding the knowledge index.
2. Comparing retrieval results for different Top-K values.
3. Asking the same question using different wording.
4. Inspecting similarity scores and retrieved document chunks.
5. Adding new knowledge documents and rebuilding the index.
6. Modifying the system instructions and observing the generated answers.
7. Asking questions that cannot be answered using the available documentation.

Understanding how these changes influence retrieval and generation is an important part of learning AI engineering.

## About AI Engineering Lab

AI Engineering Lab is a developer community focused on learning AI engineering through practical, hands-on workshops.

The objective is to go beyond simply using AI frameworks and develop a deeper understanding of the concepts, engineering decisions and technologies behind modern AI applications.

## About the Instructor

**Rahul Agarwal**

Software developer and technical instructor who transitioned from full-stack Flutter development to AI engineering.

I believe that one of the best ways to deepen our understanding of technology is to share knowledge, build together and continuously improve.

---

**Understand the concepts. Build from scratch. Keep improving.**

If you found this project useful, consider giving the repository a star and exploring the implementation on your own.