"""Ground: retrieve SOP (RAG, cited) and look up reference data."""

from sdc.agent.state import AgentState
from sdc.agent.tools import call_tool
from sdc.rag.retriever import retrieve


def retrieve_sop(state: AgentState) -> AgentState:
    query = f"{state['triage']['break_type']} {state['break_record']['description']}"
    citations = [c.model_dump() for c in retrieve(query)]
    note = f"retrieve_sop: {len(citations)} chunk(s)" if citations else "retrieve_sop: EMPTY"
    return {"citations": citations, "audit_log": [note]}


def lookup(state: AgentState) -> AgentState:
    rec = state["break_record"]
    trade = call_tool("get_trade", trade_id=rec["trade_id"])
    ssi = call_tool("get_ssi", counterparty_id=rec["counterparty_id"])
    return {"trade": trade, "ssi": ssi, "audit_log": ["lookup: get_trade, get_ssi"]}
