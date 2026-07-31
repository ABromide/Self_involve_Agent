from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from html import escape
import json
from pathlib import Path
import re
from uuid import uuid4

from self_involve_agent.template_manager import TemplateManager


_SESSION_ID_PATTERN = re.compile(r"^[A-Za-z0-9._-]+$")


def _now() -> datetime:
    return datetime.now().astimezone()


@dataclass
class SessionRecorder:
    session_id: str
    model: str
    session_dir: Path
    templates: TemplateManager
    started_at: str
    _closed: bool = field(default=False, init=False)

    @classmethod
    def start(
        cls,
        root_dir: Path,
        model: str,
        templates: TemplateManager,
        session_id: str | None = None,
    ) -> "SessionRecorder":
        started = _now()
        resolved_session_id = session_id or (
            f"{started:%Y%m%dT%H%M%S}-{uuid4().hex[:8]}"
        )
        if not _SESSION_ID_PATTERN.fullmatch(resolved_session_id):
            raise ValueError("session_id 只能包含字母、数字、点、下划线和连字符")

        session_dir = root_dir / resolved_session_id
        session_dir.mkdir(parents=True, exist_ok=False)
        recorder = cls(
            session_id=resolved_session_id,
            model=model,
            session_dir=session_dir,
            templates=templates,
            started_at=started.isoformat(timespec="seconds"),
        )
        recorder.conversation_path.touch()
        recorder._record_runtime(
            "session_started",
            session_id=resolved_session_id,
            model=model,
            system_prompt_sha256=templates.system_prompt_sha256(),
        )
        return recorder

    @property
    def runtime_path(self) -> Path:
        return self.session_dir / "runtime.jsonl"

    @property
    def conversation_path(self) -> Path:
        return self.session_dir / "conversation.jsonl"

    @property
    def html_path(self) -> Path:
        return self.session_dir / "index.html"

    def record_message(self, role: str, content: str) -> None:
        if role not in {"user", "assistant"}:
            raise ValueError("对话角色必须是 user 或 assistant")
        self._append(
            self.conversation_path,
            {
                "timestamp": self._timestamp(),
                "role": role,
                "content": content,
            },
        )
        self._render_html()

    def record_turn_started(self, turn: int, input_chars: int) -> None:
        self._record_runtime("turn_started", turn=turn, input_chars=input_chars)

    def record_turn_completed(
        self,
        turn: int,
        duration_ms: int,
        output_chars: int,
        item_types: list[str],
    ) -> None:
        self._record_runtime(
            "turn_completed",
            turn=turn,
            duration_ms=duration_ms,
            output_chars=output_chars,
            item_types=item_types,
        )

    def record_turn_failed(
        self,
        turn: int,
        duration_ms: int,
        error_type: str,
    ) -> None:
        self._record_runtime(
            "turn_failed",
            turn=turn,
            duration_ms=duration_ms,
            error_type=error_type,
        )

    def close(self, turns: int) -> None:
        if self._closed:
            return
        self._record_runtime("session_ended", turns=turns)
        self._closed = True

    def _record_runtime(self, event: str, **facts: object) -> None:
        self._append(
            self.runtime_path,
            {
                "timestamp": self._timestamp(),
                "event": event,
                **facts,
            },
        )
        self._render_html()

    def _append(self, path: Path, value: dict[str, object]) -> None:
        with path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(value, ensure_ascii=False) + "\n")

    def _render_html(self) -> None:
        runtime_rows = "".join(
            self._runtime_row(item) for item in self._read_jsonl(self.runtime_path)
        )
        conversation_rows = "".join(
            self._conversation_row(item)
            for item in self._read_jsonl(self.conversation_path)
        )
        document = self.templates.render_session(
            {
                "session_id": escape(self.session_id),
                "model": escape(self.model),
                "started_at": escape(self.started_at),
                "runtime_rows": runtime_rows,
                "conversation_rows": conversation_rows,
            }
        )
        self.html_path.write_text(document, encoding="utf-8")

    @staticmethod
    def _read_jsonl(path: Path) -> list[dict[str, object]]:
        if not path.exists():
            return []
        return [
            json.loads(line)
            for line in path.read_text(encoding="utf-8").splitlines()
            if line
        ]

    @staticmethod
    def _runtime_row(item: dict[str, object]) -> str:
        facts = {
            key: value
            for key, value in item.items()
            if key not in {"timestamp", "event"}
        }
        return (
            "<tr>"
            f"<td>{escape(str(item['timestamp']))}</td>"
            f"<td><code>{escape(str(item['event']))}</code></td>"
            f"<td><code>{escape(json.dumps(facts, ensure_ascii=False))}</code></td>"
            "</tr>"
        )

    @staticmethod
    def _conversation_row(item: dict[str, object]) -> str:
        return (
            f'<article class="message {escape(str(item["role"]))}">'
            "<header>"
            f"<strong>{escape(str(item['role']))}</strong>"
            f"<time>{escape(str(item['timestamp']))}</time>"
            "</header>"
            f"<div>{escape(str(item['content']))}</div>"
            "</article>"
        )

    @staticmethod
    def _timestamp() -> str:
        return _now().isoformat(timespec="milliseconds")
