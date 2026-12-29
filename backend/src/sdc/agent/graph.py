"""Build the LangGraph agent.

intake -> classify -> (escalate | extract) -> retrieve_sop -> lookup -> propose
       -> approve [interrupt] -> (act | log) -> log -> END
"""

from langgraph.checkpoint.base import BaseCheckpointSaver
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from sdc.agent import nodes
from sdc.agent.state import AgentState

CONFIDENCE_THRESHOLD = 0.5


def _after_classify(state: AgentState) -> str:
    triage = state["triage"]
    if triage["break_type"] == "unknown" or triage["confidence"] < CONFIDENCE_THRESHOLD:
        return "escalate"
    return "extract"


def _after_approve(state: AgentState) -> str:
    return "act" if state["decision"]["action"] in {"approve", "edit"} else "log"


def build_graph(checkpointer: BaseCheckpointSaver | None = None):
    g = StateGraph(AgentState)
    g.add_node("intake", nodes.intake)
    g.add_node("classify", nodes.classify)
    g.add_node("escalate", nodes.escalate)
    g.add_node("extract", nodes.extract)
    g.add_node("retrieve_sop", nodes.retrieve_sop)
    g.add_node("lookup", nodes.lookup)
    g.add_node("propose", nodes.propose)
    g.add_node("approve", nodes.approve)
    g.add_node("act", nodes.act)
    g.add_node("log", nodes.log)

    g.add_edge(START, "intake")
    g.add_edge("intake", "classify")
    g.add_conditional_edges("classify", _after_classify, ["escalate", "extract"])
    g.add_edge("escalate", "log")
    g.add_edge("extract", "retrieve_sop")
    g.add_edge("retrieve_sop", "lookup")
    g.add_edge("lookup", "propose")
    g.add_edge("propose", "approve")
    g.add_conditional_edges("approve", _after_approve, ["act", "log"])
    g.add_edge("act", "log")
    g.add_edge("log", END)

    return g.compile(checkpointer=checkpointer or InMemorySaver())
