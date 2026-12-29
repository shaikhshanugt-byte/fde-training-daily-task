"""Logging now; Langfuse / OpenTelemetry tracing in Sprint 4 (4.3)."""

import logging

from sdc.guardrails.redaction import redact_text


class RedactingFilter(logging.Filter):
    """Ensures account numbers never appear in log output (3.7)."""

    def filter(self, record: logging.LogRecord) -> bool:
        record.msg = redact_text(str(record.getMessage()))
        record.args = ()
        return True


def setup_logging(level: int = logging.INFO) -> None:
    handler = logging.StreamHandler()
    handler.addFilter(RedactingFilter())
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
    logging.basicConfig(level=level, handlers=[handler], force=True)


# TODO(4.3): def get_langfuse_handler() -> CallbackHandler for LangGraph runs.
