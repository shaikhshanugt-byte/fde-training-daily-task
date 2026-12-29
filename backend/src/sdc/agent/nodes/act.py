"""Act + Log. Nothing is sent or written without an approved decision."""

import logging

from sdc.agent.state import AgentState

logger = logging.getLogger(__name__)


def act(state: AgentState) -> AgentState:
    if state.get("decision", {}).get("action") not in {"approve", "edit"}:
        raise RuntimeError("act reached without human approval")
    # TODO(2.6/3.4): send via ops console and/or append to settlement batch file.
    return {"status": "completed", "audit_log": ["act: message queued for ops console (stub)"]}


def log(state: AgentState) -> AgentState:
    status = state.get("status", "in_progress")
    if state.get("decision", {}).get("action") == "reject":
        status = "rejected"
    logger.info("break %s finished: %s", state["break_record"]["break_id"], status)
    return {"status": status, "audit_log": [f"log: {status}"]}
