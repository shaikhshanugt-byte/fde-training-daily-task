import uuid

import pytest
from langgraph.types import Command

from sdc import data_access
from sdc.agent.graph import build_graph


def _start(break_id: str):
    graph = build_graph()
    config = {"configurable": {"thread_id": uuid.uuid4().hex}, "recursion_limit": 20}
    graph.invoke({"break_record": data_access.get_break(break_id).model_dump()}, config)
    return graph, config


def test_graph_pauses_before_act():
    graph, config = _start("B-001")
    snap = graph.get_state(config)
    assert snap.next == ("approve",)
    assert not any(line.startswith("act:") for line in snap.values["audit_log"])


@pytest.mark.parametrize(
    ("decision", "status"),
    [
        ({"action": "approve"}, "completed"),
        ({"action": "edit", "edited_message": "Edited by analyst"}, "completed"),
        ({"action": "reject", "comment": "wrong counterparty"}, "rejected"),
    ],
)
def test_approval_paths(decision, status):
    graph, config = _start("B-001")
    final = graph.invoke(Command(resume=decision), config)
    assert final["status"] == status
    if decision["action"] == "edit":
        assert final["proposal"]["draft_message"] == "Edited by analyst"


def test_low_confidence_escalates_without_approval():
    graph, config = _start("B-004")
    snap = graph.get_state(config)
    assert snap.next == ()
    assert snap.values["status"] == "escalated"


def test_retrieval_cites_document_and_section():
    graph, config = _start("B-001")
    citations = graph.get_state(config).values["citations"]
    assert citations
    assert citations[0]["document"] == "sop-ssi-mismatch.md"
    assert citations[0]["section"]
