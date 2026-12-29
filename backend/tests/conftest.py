import pytest

from sdc.config import get_settings


@pytest.fixture(autouse=True)
def _offline(monkeypatch):
    """Unit tests never call AWS: force the deterministic mock LLM."""
    monkeypatch.setenv("SDC_USE_MOCK_LLM", "true")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
