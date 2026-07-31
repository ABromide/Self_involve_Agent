from agents import Agent, OpenAIChatCompletionsModel, set_tracing_disabled
from openai import AsyncOpenAI

from self_involve_agent.config import Settings
from self_involve_agent.tools import current_time


def build_agent(settings: Settings) -> Agent:
    client = AsyncOpenAI(
        api_key=settings.api_key,
        base_url=settings.base_url,
    )
    model = OpenAIChatCompletionsModel(
        model=settings.model,
        openai_client=client,
    )

    set_tracing_disabled(True)
    return Agent(
        name="Self Involve Agent",
        instructions=(
            "你是一个清晰、可靠的中文助手。"
            "准确回答用户问题；需要当前时间时调用工具，不要猜测。"
        ),
        model=model,
        tools=[current_time],
    )
