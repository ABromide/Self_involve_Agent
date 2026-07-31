from agents import Runner

from self_involve_agent.agent import build_agent
from self_involve_agent.config import ConfigError, Settings


def run_chat() -> None:
    settings = Settings.from_env()
    agent = build_agent(settings)
    history: list[dict[str, object]] = []

    print("Self Involve Agent 已启动，输入 exit 或 quit 退出。")
    while True:
        user_input = input("你: ").strip()
        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            break

        history.append({"role": "user", "content": user_input})
        result = Runner.run_sync(agent, history)
        print(f"Agent: {result.final_output}")
        history = result.to_input_list()


def main() -> None:
    try:
        run_chat()
    except ConfigError as error:
        raise SystemExit(f"配置错误：{error}") from error
    except KeyboardInterrupt:
        print("\n已退出。")


if __name__ == "__main__":
    main()
