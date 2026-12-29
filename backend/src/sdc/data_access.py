"""Read-only access to the synthetic data pack (stands in for the mock REST services).

Replace with HTTP calls to the mock trade/SSI services when the data pack arrives (Appendix B).
"""

import json
from functools import lru_cache
from pathlib import Path

from sdc.config import get_settings
from sdc.schemas import BreakRecord, StandingInstruction, Trade


@lru_cache
def _load(name: str) -> list[dict]:
    path: Path = get_settings().data_dir / "sample" / name
    return json.loads(path.read_text())


def list_breaks() -> list[BreakRecord]:
    return [BreakRecord(**row) for row in _load("breaks.json")]


def get_break(break_id: str) -> BreakRecord | None:
    return next((b for b in list_breaks() if b.break_id == break_id), None)


def get_trade(trade_id: str) -> Trade | None:
    row = next((r for r in _load("trades.json") if r["trade_id"] == trade_id), None)
    return Trade(**row) if row else None


def get_ssi(counterparty_id: str) -> StandingInstruction | None:
    row = next((r for r in _load("ssi.json") if r["counterparty_id"] == counterparty_id), None)
    return StandingInstruction(**row) if row else None
