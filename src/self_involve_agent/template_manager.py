from hashlib import sha256
from pathlib import Path
from string import Template


class TemplateManager:
    """Loads versioned prompt and presentation templates."""

    def __init__(self, template_dir: Path | None = None) -> None:
        self._template_dir = template_dir or Path(__file__).with_name("templates")

    def system_prompt(self) -> str:
        return self._read("system_prompt.md").strip()

    def system_prompt_sha256(self) -> str:
        return sha256(self.system_prompt().encode("utf-8")).hexdigest()

    def render_session(self, values: dict[str, str]) -> str:
        return Template(self._read("session.html")).substitute(values)

    def _read(self, name: str) -> str:
        return (self._template_dir / name).read_text(encoding="utf-8")
