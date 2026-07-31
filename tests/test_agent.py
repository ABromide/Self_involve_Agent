from self_involve_agent.agent import build_agent
from self_involve_agent.config import Settings


def test_build_agent() -> None:
    agent = build_agent(
        Settings(
            base_url="https://example.test/v1",
            api_key="secret",
            model="test-model",
        ),
        instructions="测试系统提示词",
    )

    assert agent.name == "Self Involve Agent"
    assert agent.instructions == "测试系统提示词"
    assert [tool.name for tool in agent.tools] == ["current_time"]
