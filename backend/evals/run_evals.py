"""Offline eval runner (increments 2.5 / 4.2). Grows into the CI eval gate (4.6).

Run: uv run python evals/run_evals.py [--min-accuracy 0.8]
"""

import argparse
import json
import sys
import uuid
from pathlib import Path

from sdc import data_access
from sdc.agent.graph import build_graph

GOLDEN = Path(__file__).with_name("golden_set.jsonl")


def run(min_accuracy: float) -> int:
    cases = [json.loads(line) for line in GOLDEN.read_text().splitlines() if line.strip()]
    graph = build_graph()
    correct_type = correct_sop = 0
    for case in cases:
        config = {"configurable": {"thread_id": uuid.uuid4().hex}}
        record = data_access.get_break(case["break_id"])
        state = graph.invoke({"break_record": record.model_dump()}, config)
        correct_type += state["triage"]["break_type"] == case["expected_break_type"]
        docs = {c["document"] for c in state.get("citations", [])}
        correct_sop += case["expected_sop"] in docs

    n = len(cases)
    report = {"cases": n, "type_accuracy": correct_type / n, "sop_hit_rate": correct_sop / n}
    print(json.dumps(report, indent=2))
    return 0 if report["type_accuracy"] >= min_accuracy else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--min-accuracy", type=float, default=0.8)
    sys.exit(run(parser.parse_args().min_accuracy))
