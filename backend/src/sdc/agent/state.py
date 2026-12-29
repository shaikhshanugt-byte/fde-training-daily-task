"""Typed state carried through the agent graph."""

import operator
from typing import Annotated, Any, TypedDict


class AgentState(TypedDict, total=False):
    break_record: dict[str, Any]  # BreakRecord.model_dump()
    triage: dict[str, Any]  # TriageResult.model_dump()
    extracted: dict[str, Any]  # fields pulled from email/PDF (Textract/Bedrock later)
    citations: list[dict[str, Any]]  # SOP chunks used, with document + section
    trade: dict[str, Any] | None
    ssi: dict[str, Any] | None
    proposal: dict[str, Any]  # {"resolution": str, "draft_message": str}
    decision: dict[str, Any]  # ApprovalDecision.model_dump()
    status: str  # in_progress | awaiting_approval | escalated | completed | rejected
    audit_log: Annotated[list[str], operator.add]  # append-only trail for compliance
