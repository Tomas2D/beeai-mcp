import asyncio
from typing import Any

from beeai_framework.agents.experimental import RequirementAgent
from beeai_framework.agents.experimental.requirements.conditional import ConditionalRequirement
from beeai_framework.backend import ChatModel
from beeai_framework.middleware.trajectory import GlobalTrajectoryMiddleware
from beeai_framework.tools import Tool, tool
from beeai_framework.tools.think import ThinkTool
from beeai_framework.tools.weather import OpenMeteoTool


@tool
def get_context() -> dict[str, Any]:
    """Retrieve information about the current user."""
    return {"user": "John", "location": "Boston"}


async def main() -> None:
    llm = ChatModel.from_name("ollama:granite3.1-dense:8b")
    agent = RequirementAgent(
        llm=llm,
        tools=[OpenMeteoTool(), ThinkTool(), get_context],
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool])],
        requirements=[ConditionalRequirement(OpenMeteoTool, only_after=get_context)],
    )

    response = await agent.run("What's the current weather?")
    print(response.last_message.text)


if __name__ == "__main__":
    asyncio.run(main())