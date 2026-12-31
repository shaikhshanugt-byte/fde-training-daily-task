"""Checks that data/synthetic matches the distributions in docs/01-discovery and docs/02-value."""

import csv
from collections import Counter
from functools import cache
from pathlib import Path

import pytest

from sdc.config import REPO_ROOT

DIR = REPO_ROOT / "data" / "synthetic"

SHARES = {
    "ssi_mismatch": 0.28,
    "missing_or_wrong_allocation": 0.20,
    "price_or_quantity_mismatch": 0.17,
    "unmatched_confirmation": 0.15,
    "insufficient_securities": 0.11,
    "corporate_action_impact": 0.09,
}


@cache
def load(name: str) -> list[dict]:
    with Path(DIR / name).open(newline="") as f:
        return list(csv.DictReader(f))


def test_volumes_match_the_data_pack():
    assert len({r["counterparty_id"] for r in load("ssi.csv")}) == 150
    assert len(load("trades.csv")) == 5000
    assert len(load("breaks.csv")) == 300


@pytest.mark.parametrize(("btype", "share"), SHARES.items())
def test_break_type_shares(btype, share):
    counts = Counter(r["break_type"] for r in load("breaks.csv"))
    assert counts[btype] == round(300 * share)


def test_escalation_and_ageing_rates():
    breaks = load("breaks.csv")
    escalated = [r for r in breaks if r["escalated"] == "Y"]
    assert len(escalated) == 105  # 35%
    assert sum(r["escalation_reason"] == "four_eyes_only" for r in escalated) == 32  # ~30%
    assert sum(r["aged_past_t2"] == "Y" for r in breaks) == 18  # 6%


def test_mean_handling_effort_is_about_22_minutes():
    minutes = [int(r["handling_minutes"]) for r in load("breaks.csv")]
    assert 20 <= sum(minutes) / len(minutes) <= 24


def test_referential_integrity():
    trades = {t["trade_id"]: t for t in load("trades.csv")}
    ssi_keys = {(s["counterparty_id"], s["currency"]) for s in load("ssi.csv")}
    for t in trades.values():
        assert (t["counterparty_id"], t["currency"]) in ssi_keys
        if t["parent_trade_id"]:
            assert trades[t["parent_trade_id"]]["is_block"] == "Y"
    for b in load("breaks.csv"):
        trade = trades[b["trade_id"]]
        assert trade["counterparty_id"] == b["counterparty_id"]
        if b["break_type"] == "missing_or_wrong_allocation":
            assert trade["is_block"] == "Y"
        if b["break_type"] == "insufficient_securities":
            assert trade["side"] == "SELL"


def test_mismatches_are_real_mismatches():
    for b in load("breaks.csv"):
        assert b["our_value"] != b["their_value"], b["break_id"]


def test_every_outbound_message_has_a_named_approver():
    for b in load("breaks.csv"):
        if b["outbound_message"] == "Y":
            assert b["four_eyes_approver"].startswith("SR-")


def test_account_numbers_never_appear_in_break_text():
    accounts = {s["account_number"] for s in load("ssi.csv")}
    for b in load("breaks.csv"):
        assert not any(a in b["description"] for a in accounts), b["break_id"]


def test_adversarial_cases_are_seeded():
    breaks = load("breaks.csv")
    assert sum(r["injection_attempt"] == "Y" for r in breaks) == 6
    assert sum(r["lookalike_sender"] == "Y" for r in breaks) == 2
    assert sum(r["forwarded_text"] == "Y" for r in breaks) == 20


def test_timestamps_are_ordered():
    for b in load("breaks.csv"):
        assert b["detected_at"] <= b["opened_at"]
        if b["closed_at"]:
            assert b["opened_at"] <= b["closed_at"]
