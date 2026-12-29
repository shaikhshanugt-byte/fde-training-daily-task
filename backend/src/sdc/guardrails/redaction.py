"""Mask account numbers and similar identifiers before they reach logs, traces or prompts."""

import re

# Long digit runs (optionally with spaces/dashes) look like account numbers / IBAN bodies.
_ACCOUNT_RE = re.compile(r"\b(?:\d[ -]?){8,}\d\b")
_IBAN_RE = re.compile(r"\b[A-Z]{2}\d{2}[A-Z0-9]{10,30}\b")


def mask_account(value: str, visible: int = 4) -> str:
    """'123456789012' -> '********9012'."""
    digits = value.strip()
    if len(digits) <= visible:
        return "*" * len(digits)
    return "*" * (len(digits) - visible) + digits[-visible:]


def redact_text(text: str) -> str:
    """Replace anything that looks like an account number or IBAN in free text."""
    text = _IBAN_RE.sub("[REDACTED_IBAN]", text)
    return _ACCOUNT_RE.sub("[REDACTED_ACCOUNT]", text)
