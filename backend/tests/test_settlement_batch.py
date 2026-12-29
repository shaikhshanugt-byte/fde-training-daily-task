import pytest

from sdc.integrations.settlement_batch import (
    BatchInstruction,
    build_batch_file,
    parse_response_file,
)


def test_round_trip():
    content = build_batch_file(
        [BatchInstruction("B-001", "T-1001", "CP-ALPHA", "UPDATE_SSI", "analyst.a")]
    )
    assert content.splitlines()[1] == "B-001|T-1001|CP-ALPHA|UPDATE_SSI|analyst.a"
    assert parse_response_file("break_id|status\nB-001|ACCEPTED\n") == {"B-001": "ACCEPTED"}


def test_unapproved_write_is_blocked():
    with pytest.raises(ValueError, match="unapproved"):
        build_batch_file([BatchInstruction("B-001", "T-1001", "CP-ALPHA", "UPDATE_SSI", "")])
