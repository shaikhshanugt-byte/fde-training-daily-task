# SDC backend

Python 3.12, managed with [uv](https://docs.astral.sh/uv/). FastAPI + LangGraph + MCP + Bedrock.

```bash
uv sync                                   # create .venv and install deps (incl. dev group)
cp .env.example .env                      # optional; defaults run fully offline (mock LLM)
uv run uvicorn sdc.api.main:app --reload  # API on http://localhost:8000  (docs: /docs)

uv run pytest                             # tests
uv run ruff check . && uv run ruff format --check .   # lint + format check
uv run ruff check --fix . && uv run ruff format .     # auto-fix
uv run python evals/run_evals.py          # offline evals on evals/golden_set.jsonl

uv run python -m sdc.mcp_servers.trade_lookup.server  # MCP servers (stdio)
uv run python -m sdc.mcp_servers.ssi_lookup.server
```

Add a dependency: `uv add <pkg>` (runtime) or `uv add --dev <pkg>` (dev). Commit `uv.lock`.

## Layout (`src/sdc/`)

| Module | Purpose | Increments |
|---|---|---|
| `api/` | FastAPI app for the ops console | 3.3 |
| `agent/` | LangGraph `graph.py`, typed `state.py`, `nodes/`, `tools.py` | 2.2, 2.6, 2.8 |
| `llm/bedrock.py` | Converse wrapper, token logging, JSON retry | 1.0, 2.1 |
| `rag/` | SOP ingest + retriever (local stub → Bedrock KB) | 2.3–2.5 |
| `mcp_servers/` | Read-only `trade_lookup`, `ssi_lookup` MCP servers | 2.7 |
| `integrations/settlement_batch.py` | Legacy Settlement Core batch file | 3.4 |
| `guardrails/` | Redaction now; Bedrock Guardrails later | 3.7 |
| `observability/` | Redacting logs; Langfuse later | 4.3 |

`SDC_USE_MOCK_LLM=true` (default) runs the graph with deterministic stubs, so tests never need AWS.
Mark tests that call real AWS with `@pytest.mark.aws`.

Note: the installed MCP SDK is 2.x, where `FastMCP` is now `mcp.server.mcpserver.MCPServer`.
