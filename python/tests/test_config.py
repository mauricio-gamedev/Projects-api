import pytest

from projects_api_agents.config import ensure_api_key_configured


def test_rejects_missing_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="OPENAI_API_KEY"):
        ensure_api_key_configured()


def test_accepts_configured_api_key_without_returning_it() -> None:
    assert ensure_api_key_configured("test-only-not-a-real-key") is None
