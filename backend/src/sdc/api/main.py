"""FastAPI app. Run: uv run uvicorn sdc.api.main:app --reload"""

import uuid
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from langgraph.types import Command
from pydantic import BaseModel

from sdc import __version__, data_access
from sdc.agent.graph import build_graph
from sdc.config import get_settings
from sdc.observability import setup_logging
from sdc.schemas import ApprovalDecision, BreakRecord

setup_logging()
settings = get_settings()

app = FastAPI(title="Settlement Desk Copilot", version=__version__)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory checkpointer: fine for local dev. Swap for AgentCore Memory / a DB in Sprint 3.
graph = build_graph()


class RunView(BaseModel):
    thread_id: str
    status: str
    awaiting_approval: bool
    triage: dict[str, Any] | None = None
    proposal: dict[str, Any] | None = None
    citations: list[dict[str, Any]] = []
    audit_log: list[str] = []


def _config(thread_id: str) -> dict:
    return {"configurable": {"thread_id": thread_id}, "recursion_limit": settings.max_agent_steps}


def _view(thread_id: str) -> RunView:
    snap = graph.get_state(_config(thread_id))
    if not snap.values:
        raise HTTPException(404, f"run {thread_id} not found")
    v = snap.values
    awaiting = "approve" in snap.next
    return RunView(
        thread_id=thread_id,
        status="awaiting_approval" if awaiting else v.get("status", "in_progress"),
        awaiting_approval=awaiting,
        triage=v.get("triage"),
        proposal=v.get("proposal"),
        citations=v.get("citations", []),
        audit_log=v.get("audit_log", []),
    )


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok", "version": __version__}


@app.get("/api/breaks")
def list_breaks() -> list[BreakRecord]:
    return data_access.list_breaks()


@app.post("/api/breaks/{break_id}/runs")
def start_run(break_id: str) -> RunView:
    record = data_access.get_break(break_id)
    if record is None:
        raise HTTPException(404, f"break {break_id} not found")
    thread_id = f"{break_id}-{uuid.uuid4().hex[:8]}"
    graph.invoke({"break_record": record.model_dump()}, _config(thread_id))
    return _view(thread_id)


@app.get("/api/runs/{thread_id}")
def get_run(thread_id: str) -> RunView:
    return _view(thread_id)


@app.post("/api/runs/{thread_id}/decision")
def decide(thread_id: str, decision: ApprovalDecision) -> RunView:
    if not _view(thread_id).awaiting_approval:
        raise HTTPException(409, "run is not awaiting approval")
    graph.invoke(Command(resume=decision.model_dump()), _config(thread_id))
    return _view(thread_id)
