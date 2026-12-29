import logging

from sdc.guardrails.redaction import mask_account, redact_text
from sdc.observability import RedactingFilter


def test_mask_account():
    assert mask_account("123456789012") == "********9012"
    assert mask_account("12") == "**"


def test_redact_text():
    out = redact_text("pay to 1234 5678 9012 or DE89370400440532013000 please")
    assert "9012" not in out
    assert "DE89" not in out
    assert "[REDACTED_ACCOUNT]" in out


def test_logs_never_contain_account_numbers():
    record = logging.LogRecord("t", logging.INFO, __file__, 1, "acct %s", ("000111222333",), None)
    RedactingFilter().filter(record)
    assert "000111222333" not in record.getMessage()
