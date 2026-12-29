"""Legacy Settlement Core integration: flat batch file out, response file back (increment 3.4).

Settlement Core has no API. It accepts a file at the 18:00 cut-off and returns a response file.
Only approved instructions may be written (no autonomous writes to the core).
"""

import csv
import io
from dataclasses import dataclass

HEADER = ["break_id", "trade_id", "counterparty_id", "instruction", "approved_by"]


@dataclass(frozen=True)
class BatchInstruction:
    break_id: str
    trade_id: str
    counterparty_id: str
    instruction: str
    approved_by: str


def build_batch_file(items: list[BatchInstruction]) -> str:
    missing = [i.break_id for i in items if not i.approved_by]
    if missing:
        raise ValueError(f"unapproved instructions cannot be written: {missing}")
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter="|", lineterminator="\n")
    writer.writerow(HEADER)
    for i in items:
        writer.writerow([i.break_id, i.trade_id, i.counterparty_id, i.instruction, i.approved_by])
    return buf.getvalue()


def parse_response_file(content: str) -> dict[str, str]:
    """Response file lines: ``break_id|ACCEPTED`` or ``break_id|REJECTED``."""
    rows = csv.reader(io.StringIO(content), delimiter="|")
    return {r[0]: r[1] for r in rows if len(r) >= 2 and r[0] != "break_id"}


# TODO(3.4): upload to the S3 drop folder and poll the response folder.
