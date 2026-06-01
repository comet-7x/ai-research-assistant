# AI Research Assistant

A multi-agent research pipeline built with [openai-agents-python](https://github.com/openai/openai-agents-python). Given a research question, it automatically searches the web, queries a local knowledge base, runs analysis code, and produces a structured Markdown report.

## Architecture

```
User Question
      │
      ▼
Orchestrator Agent
      │
      ├──handoff──► Researcher Agent  (web_search + rag_search)
      ├──handoff──► Analyst Agent     (code_interpreter)
      └──handoff──► Reporter Agent    (shell → saves report)
```

### Tools

| Tool | Description |
|---|---|
| `web_search` | DuckDuckGo search — no API key required |
| `rag_search` | Keyword search over local `.md`/`.txt` files in `knowledge_base/` |
| `code_interpreter` | Executes Python in a subprocess (30s timeout, output captured) |
| `shell` | Runs shell commands with a blocklist for dangerous patterns |

## Quick Start

### 1. Clone and install

```bash
git clone https://github.com/comet-7x/ai-research-assistant.git
cd ai-research-assistant
uv sync
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env and set your API key
```

**Option A — OpenAI official:**
```env
OPENAI_API_KEY=sk-...
```

**Option B — Custom endpoint (e.g. local Qwen via vLLM):**
```env
RESEARCH_BASE_URL=http://your-server:9912/v1
RESEARCH_API_KEY=EMPTY
RESEARCH_MODEL=Qwen/Qwen3.5-27B
```

### 3. (Optional) Add knowledge base documents

Place `.md` or `.txt` files in `knowledge_base/` for the RAG search tool to index:

```bash
cp your-notes.md knowledge_base/
```

### 4. Run

```bash
uv run research "Compare PostgreSQL vs MongoDB for high-concurrency writes"
```

Or with Python:

```bash
uv run python -m research_assistant.main "Your research question here"
```

Reports are saved to `reports/` as Markdown files.

## Development

```bash
# Install dev dependencies and pre-commit hooks
uv sync
uv run pre-commit install

# Run pre-commit checks manually
uv run pre-commit run --all-files

# Run tests
uv run pytest -v
```

## Project Structure

```
ai-research-assistant/
├── src/research_assistant/
│   ├── config.py           # Model configuration
│   ├── main.py             # CLI entry point
│   ├── agents/             # Orchestrator, Researcher, Analyst, Reporter
│   └── tools/              # web_search, rag_search, code_interpreter, shell
├── knowledge_base/         # Your local documents for RAG
├── reports/                # Generated reports (git-ignored)
└── tests/                  # Unit tests (no LLM calls)
```
