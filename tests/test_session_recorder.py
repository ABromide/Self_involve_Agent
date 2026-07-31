import json

from self_involve_agent.session_recorder import SessionRecorder
from self_involve_agent.template_manager import TemplateManager


def test_session_recorder_separates_logs_and_renders_safe_html(tmp_path) -> None:
    recorder = SessionRecorder.start(
        root_dir=tmp_path,
        model="test-model",
        templates=TemplateManager(),
        session_id="session-test",
    )
    unsafe_message = "<script>alert('xss')</script>"

    recorder.record_message("user", unsafe_message)
    recorder.record_turn_started(turn=1, input_chars=len(unsafe_message))
    recorder.record_message("assistant", "安全回复")
    recorder.record_turn_completed(
        turn=1,
        duration_ms=12,
        output_chars=4,
        item_types=["MessageOutputItem"],
    )
    recorder.close(turns=1)

    session_dir = tmp_path / "session-test"
    runtime_lines = [
        json.loads(line)
        for line in (session_dir / "runtime.jsonl").read_text().splitlines()
    ]
    conversation_lines = [
        json.loads(line)
        for line in (session_dir / "conversation.jsonl").read_text().splitlines()
    ]
    html = (session_dir / "index.html").read_text()

    assert [item["event"] for item in runtime_lines] == [
        "session_started",
        "turn_started",
        "turn_completed",
        "session_ended",
    ]
    assert runtime_lines[0]["session_id"] == "session-test"
    assert len(runtime_lines[0]["system_prompt_sha256"]) == 64
    assert [item["role"] for item in conversation_lines] == ["user", "assistant"]
    assert unsafe_message not in (session_dir / "runtime.jsonl").read_text()
    assert "turn_completed" not in (session_dir / "conversation.jsonl").read_text()
    assert unsafe_message not in html
    assert "&lt;script&gt;" in html
    assert "test-model" in html
    assert "turn_completed" in html
