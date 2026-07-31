import pytest

from self_involve_agent.config import ConfigError, Settings


def test_settings_from_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_BASE_URL", "https://example.test/v1")
    monkeypatch.setenv("LLM_API_KEY", "secret")
    monkeypatch.setenv("LLM_MODEL", "test-model")

    settings = Settings.from_env()

    assert settings == Settings(
        base_url="https://example.test/v1",
        api_key="secret",
        model="test-model",
    )


def test_settings_reports_missing_values(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LLM_BASE_URL", raising=False)
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    monkeypatch.setenv("LLM_MODEL", "test-model")

    with pytest.raises(ConfigError, match="LLM_BASE_URL, LLM_API_KEY"):
        Settings.from_env()
