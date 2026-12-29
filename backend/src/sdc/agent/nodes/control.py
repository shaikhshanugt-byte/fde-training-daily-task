"""Control: human approval gate (interrupt) and escalation."""

from langgraph.types import interrupt

from sdc.agent.state import AgentState
from sdc.schemas import ApprovalDecision


def approve(state: AgentState) -> AgentState:
    """Pause the graph until an analyst approves, edits or rejects (increment 2.8)."""
    raw = interrupt({"proposal": state["proposal"], "triage": state["triage"]})
    decision = ApprovalDecision.model_validate(raw)
    update: AgentState = {
        "decision": decision.model_dump(),
        "audit_log": [f"approve: {decision.action} by {decision.reviewer}"],
    }
    if decision.action == "edit" and decision.edited_message:
        update["proposal"] = {**state["proposal"], "draft_message": decision.edited_message}
    return update


def escalate(state: AgentState) -> AgentState:
    return {"status": "escalated", "audit_log": ["escalate: low confidence or unknown type"]}
