from agents import Agent, OpenAIChatCompletionsModel, set_tracing_disabled
from openai import AsyncOpenAI

from self_involve_agent.config import Settings
from self_involve_agent.tools import current_time


def build_agent(settings: Settings, instructions: str) -> Agent:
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
        instructions=instructions,
        model=model,
        tools=[current_time],
    )
