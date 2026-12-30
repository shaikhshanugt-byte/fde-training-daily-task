# fde-training-daily-task: Settlement Desk Copilot

A multi-step AI copilot for post-trade exception handling at Northbridge Securities (fictional).
The full brief is in [`docs/Evolving_Project_Settlement_Desk_Copilot.pdf`](docs/).

## Roles

Solo project: I wear every hat from the brief myself, sprint by sprint.

| Hat | What I own in it |
|---|---|
| Client Lead | Problem, value and the story; leads discovery |
| Solution Architect | Options, design, trade-offs; where the agent stops |
| AI Builder | Models, RAG, agents and tools |
| Platform and DevOps | Environments, deployment, pipelines and cost |
| Trust and Eval | Security, governance, evals and risk |

## Pilot slice

SSI-mismatch and allocation breaks for one shift; read-only lookups and SOP references; drafts
approved by an analyst; no writes to the Settlement Core.

Problem statement last confirmed: **Day 3 (2026-12-30), confirmed with changes**. See
[`docs/02-value`](docs/02-value/README.md).

## Repository layout

```
backend/     Python 3.12 · uv · FastAPI · LangGraph · MCP · Bedrock · ruff · pytest
  src/sdc/   api/ agent/ llm/ rag/ mcp_servers/ integrations/ guardrails/ observability/
  tests/     pytest suite (offline: mock LLM, no AWS needed)
  evals/     golden_set.jsonl, run_evals.py
frontend/    React 19 · TypeScript · Vite · Vitest · Testing Library · oxlint
data/        synthetic sample data and SOPs (never real data)
docs/        program PDFs + 01-discovery … 07-runbook, role-logs
infra/       CDK or Terraform (Sprint 3–4)
.github/     CI: lint, test and eval for the backend; lint, test and build for the frontend
```

## Quick start

```bash
# backend (terminal 1)
cd backend
uv sync
uv run uvicorn sdc.api.main:app --reload      # http://localhost:8000/docs

# frontend (terminal 2)
cd frontend
npm install
npm run dev                                   # http://localhost:5173
```

Checks to run before opening a PR:

```bash
cd backend  && uv run ruff check . && uv run ruff format --check . && uv run pytest
cd frontend && npm run lint && npm test && npm run build
```

The backend runs offline by default (`SDC_USE_MOCK_LLM=true`). To call Bedrock, set
`SDC_USE_MOCK_LLM=false` in `backend/.env` and use your SageMaker execution role. Do not use access keys.

## What works today

The agent graph runs end to end: intake → classify → (escalate | extract) → retrieve SOP →
lookup (trade and SSI) → propose → **human approval (interrupt)** → act or reject → log.
Most nodes are stubs marked `TODO(<increment id>)`. Replace them one increment at a time.

## Conventions (from the brief)

- One small PR per increment. Before merging, I review it wearing a different hat from the one I built it in.
- Disclose AI-assisted commits in the PR description. The author must be able to explain every line.
- No real client data, no secrets, and no model keys in notebooks or logs.
- Once the Sprint 4 gate exists, every PR that changes prompts or retrieval must run the offline evals.
