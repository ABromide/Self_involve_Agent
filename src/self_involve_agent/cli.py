from pathlib import Path
from time import perf_counter

from agents import Runner

from self_involve_agent.agent import build_agent
from self_involve_agent.config import ConfigError, Settings
from self_involve_agent.session_recorder import SessionRecorder
from self_involve_agent.template_manager import TemplateManager


def run_chat() -> None:
    settings = Settings.from_env()
    templates = TemplateManager()
    agent = build_agent(settings, instructions=templates.system_prompt())
    recorder = SessionRecorder.start(
        root_dir=Path("data/sessions"),
        model=settings.model,
        templates=templates,
    )
    history: list[dict[str, object]] = []
    turns = 0

    print("Self Involve Agent 已启动，输入 exit 或 quit 退出。")
    print(f"Session: {recorder.session_id}")
    print(f"HTML: {recorder.html_path}")
    try:
        while True:
            user_input = input("你: ").strip()
            if not user_input:
                continue
            if user_input.lower() in {"exit", "quit"}:
                break

            turns += 1
            recorder.record_message("user", user_input)
            recorder.record_turn_started(turn=turns, input_chars=len(user_input))
            started = perf_counter()
            history.append({"role": "user", "content": user_input})
            try:
                result = Runner.run_sync(agent, history)
            except Exception as error:
                recorder.record_turn_failed(
                    turn=turns,
                    duration_ms=round((perf_counter() - started) * 1000),
                    error_type=type(error).__name__,
                )
                raise

            output = str(result.final_output)
            recorder.record_message("assistant", output)
            recorder.record_turn_completed(
                turn=turns,
                duration_ms=round((perf_counter() - started) * 1000),
                output_chars=len(output),
                item_types=[type(item).__name__ for item in result.new_items],
            )
            print(f"Agent: {output}")
            history = result.to_input_list()
    finally:
        recorder.close(turns=turns)


def main() -> None:
    try:
        run_chat()
    except ConfigError as error:
        raise SystemExit(f"配置错误：{error}") from error
    except KeyboardInterrupt:
        print("\n已退出。")


if __name__ == "__main__":
    main()
