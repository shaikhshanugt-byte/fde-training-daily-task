"""Decide: propose a resolution and draft the counterparty message."""

from sdc.agent.state import AgentState


def propose(state: AgentState) -> AgentState:
    # TODO(2.6): LLM drafts resolution + message grounded in citations/trade/ssi.
    rec, triage = state["break_record"], state["triage"]
    sources = ", ".join(f"{c['document']} §{c['section']}" for c in state.get("citations", []))
    proposal = {
        "resolution": f"{triage['next_step']} (break type: {triage['break_type']})",
        "draft_message": (
            f"Dear {rec['counterparty_id']} operations team,\n\n"
            f"Regarding trade {rec['trade_id']}: we have identified a {triage['break_type']} "
            "and would be grateful if you could confirm your details.\n\nKind regards,\n"
            "Northbridge Settlement Operations"
        ),
        "sources": sources or "none",
    }
    return {"proposal": proposal, "audit_log": ["propose: draft ready"]}
