"""Domain models shared by the API, agent and tools."""

from enum import StrEnum

from pydantic import BaseModel, Field


class BreakType(StrEnum):
    SSI_MISMATCH = "ssi_mismatch"
    ALLOCATION = "missing_or_wrong_allocation"
    PRICE_QUANTITY = "price_or_quantity_mismatch"
    UNMATCHED_CONFIRMATION = "unmatched_confirmation"
    CORPORATE_ACTION = "corporate_action_impact"
    INSUFFICIENT_SECURITIES = "insufficient_securities"
    UNKNOWN = "unknown"


class Severity(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class BreakRecord(BaseModel):
    """A trade break as it arrives at the desk (from the break file or an email)."""

    break_id: str
    trade_id: str
    counterparty_id: str
    description: str
    source: str = "break_file"


class TriageResult(BaseModel):
    """Structured output of the triage call (increment 2.1)."""

    break_type: BreakType
    severity: Severity
    missing_fields: list[str] = Field(default_factory=list)
    next_step: str
    confidence: float = Field(ge=0.0, le=1.0)


class Trade(BaseModel):
    trade_id: str
    counterparty_id: str
    isin: str
    side: str
    quantity: float
    price: float
    trade_date: str
    settlement_date: str


class StandingInstruction(BaseModel):
    counterparty_id: str
    custodian_bic: str
    account_number: str  # CONFIDENTIAL - always mask before logging/returning to a model
    currency: str


class Citation(BaseModel):
    document: str
    section: str
    snippet: str


class ApprovalDecision(BaseModel):
    """Human decision at the approval gate (increment 2.8)."""

    action: str = Field(pattern="^(approve|edit|reject)$")
    edited_message: str | None = None
    reviewer: str = "analyst"
    comment: str | None = None
