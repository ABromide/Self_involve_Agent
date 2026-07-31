from dataclasses import dataclass
import os

from dotenv import load_dotenv


class ConfigError(ValueError):
    """Raised when required model configuration is missing."""


@dataclass(frozen=True)
class Settings:
    base_url: str
    api_key: str
    model: str

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        values = {
            "base_url": os.getenv("LLM_BASE_URL", "").strip(),
            "api_key": os.getenv("LLM_API_KEY", "").strip(),
            "model": os.getenv("LLM_MODEL", "").strip(),
        }
        missing = [name for name, value in values.items() if not value]
        if missing:
            variables = ", ".join(f"LLM_{name.upper()}" for name in missing)
            raise ConfigError(f"缺少必要配置：{variables}")
        return cls(**values)
