# LLM Learning Monorepo

My collection of hands-on Python projects, course exercises, and experiments with large language models. Topics include OpenAI and Anthropic APIs, prompt engineering, retrieval-augmented generation (RAG), evaluation, tool use, and AI agents.

## Repository structure

```text
llm-project-monorepo/
├── working-with-openAI-api/
│   ├── building_conversations/
│   └── prompting/
├── anthropic-api-fundamentals/
├── building-with-claude-api/
│   ├── claude_features/
│   ├── prompt_engineering/
│   ├── prompt_eval/
│   ├── tool_use/
│   ├── RAG_Agentic_search/
│   └── code-reference-notebooks/
├── Langchain/
│   ├── LANGCHAIN-RAG/
│   ├── RAG-PDF-local/
│   └── agent_using_LangGraph/
├── RAG/
│   └── RAG-Ollama/
└── agent/
    ├── ReAct-Agent/
    └── huggingface-agent-course/
        └── smolagents/
```

## Projects and examples

| Folder | Focus | What it contains |
| --- | --- | --- |
| [OpenAI API](working-with-openAI-api/) | API fundamentals | Chat completions, text generation, summarization, cost calculation, zero-shot, one-shot, and few-shot prompting; conversation history, system messages, and guardrail examples. |
| [Anthropic API fundamentals](anthropic-api-fundamentals/) | Getting started with Claude | API requests, a chatbot, model comparisons, generation parameters, streaming, and image inputs. |
| [Building with Claude](building-with-claude-api/) | Applied Claude workflows | System prompts, structured data, prompt engineering, evaluations, tool calling, web search, text editing, and retrieval experiments. |
| [LangChain RAG](Langchain/LANGCHAIN-RAG/) | Document question answering | Load Markdown documents, split text, generate OpenAI embeddings, store them in Chroma, and query with retrieved context. |
| [PDF retrieval](Langchain/RAG-PDF-local/) | PDF ingestion and indexing | Load PDFs and update a Chroma database. The embedding function currently uses AWS Bedrock, with an Ollama alternative commented out. |
| [LangGraph agents](Langchain/agent_using_LangGraph/) | Stateful agent workflows | Graph components, search tools, persistence, streaming, and human-in-the-loop examples. |
| [RAG with Ollama](RAG/RAG-Ollama/) | Local document question answering | Embed Markdown chunks with Ollama, retrieve them using NumPy cosine similarity, and generate answers through a local chat model. |
| [ReAct agent](agent/ReAct-Agent/) | Reasoning and tool use | An OpenAI-based agent example with a reasoning, action, and observation loop. |
| [Hugging Face agent course](agent/huggingface-agent-course/) | Agent and tool fundamentals | Custom tool definitions and agent examples using `smolagents`. |

### Inside the Claude examples

- [Claude features](building-with-claude-api/claude_features/): extended thinking, images, PDFs, prompt caching, and code execution.
- [Prompt engineering](building-with-claude-api/prompt_engineering/) and [evaluation](building-with-claude-api/prompt_eval/): prompt experiments, dataset generation, code/model graders, and report generation.
- [Tool use](building-with-claude-api/tool_use/): tool schemas, execution helpers, web search, and a text editor tool.
- [Retrieval experiments](building-with-claude-api/RAG_Agentic_search/): section-based chunking, Voyage AI embeddings, vector search, BM25, and a combined retriever.
- [Reference notebooks](building-with-claude-api/code-reference-notebooks/): worked examples and a [CLI project with an MCP client and server](building-with-claude-api/code-reference-notebooks/cli_project_COMPLETE/).

## Getting started

Each folder is an independent example or project. There is no shared dependency file or single command that runs everything.

1. Choose a project above and read its README, if available.
2. Open a terminal in that project folder and create a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, use `.venv\Scripts\activate`.

3. Install the project's dependencies. Where a `requirements.txt` exists:

   ```bash
   python -m pip install -r requirements.txt
   ```

   Projects with a `pyproject.toml` declare their own dependencies and Python requirements. For example, `RAG/RAG-Ollama/` requires Python 3.14 or newer. For folders without a manifest, inspect the selected script's imports to identify the packages needed.

4. Configure credentials or local services for your selected example.
5. Run scripts from their project folder so relative document and data paths resolve correctly.

### Credentials and services

| Service | Configuration |
| --- | --- |
| OpenAI | Set `OPENAI_API_KEY` for clients that read the environment. Some exercises contain an explicit `<OPENAI_API_TOKEN>` placeholder and need their client initialization adjusted before running. |
| Anthropic | Set `ANTHROPIC_API_KEY`. Many scripts load a local `.env` file with `python-dotenv`. |
| Tavily | Set `TAVILY_API_KEY` for the search examples. |
| Voyage AI | Set `VOYAGE_API_KEY` for the Claude retrieval experiments. |
| AWS Bedrock | Configure the `default` AWS credentials profile with access to the embedding model in `us-east-1` for the PDF example. |
| Ollama | Start a local Ollama service and install the models named in the selected script. |
| Hugging Face | Configure authentication as required by the selected inference model in the `smolagents` examples. |

Keep real credentials out of source files and commits. A `.env` file only takes effect when the script loads it or its variables are exported into the shell.

## Example workflows

### Query Markdown documents with LangChain

After installing the dependencies and configuring OpenAI access for [LangChain RAG](Langchain/LANGCHAIN-RAG/), run these commands from the repository root:

```bash
cd Langchain/LANGCHAIN-RAG
python create_database.py
python query_data.py "How does Alice meet the Mad Hatter?"
```

### Explore local RAG with Ollama

The [local RAG script](RAG/RAG-Ollama/rag.py) reads Markdown files from `docs/`, creates embeddings, and starts an interactive question loop. Install the project's dependencies, start Ollama, and ensure the models configured as `EMBED_MODEL` and `CHAT_MODEL` are installed. Then, from the repository root:

```bash
cd RAG/RAG-Ollama
python rag.py
```

## Suggested learning path

1. Start with `working-with-openAI-api/` or `anthropic-api-fundamentals/` for requests and conversations.
2. Explore prompting, evaluation, and tool use in `building-with-claude-api/`.
3. Study document retrieval in `Langchain/` and `RAG/`.
4. Explore agent loops in `agent/` and stateful workflows in `Langchain/agent_using_LangGraph/`.
5. Use the reference notebooks and MCP CLI project to connect the concepts.

## Project status

This is a learning repository with examples at different stages of completion. Some files are exercise snippets and need missing imports, credentials, additional packages, or supporting files before they can run independently. Model names and SDK usage reflect when each example was written; check compatibility with your environment before running.
