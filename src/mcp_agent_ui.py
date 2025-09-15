import asyncio
import logging

from beeai_framework.adapters.beeai_platform.backend.chat import BeeAIPlatformChatModel
from beeai_framework.adapters.beeai_platform.serve.server import BeeAIPlatformServer
from beeai_framework.agents.experimental.requirements.ask_permission import AskPermissionRequirement
from beeai_sdk.a2a.extensions import AgentDetail
from mcp.client.streamable_http import streamablehttp_client

from mcp.client.sse import sse_client
from beeai_framework.agents.experimental import RequirementAgent
from beeai_framework.backend import ChatModel
from beeai_framework.middleware.trajectory import GlobalTrajectoryMiddleware
from beeai_framework.tools import Tool
from beeai_framework.tools.mcp import MCPTool


logging.getLogger("opentelemetry.exporter.otlp.proto.http._log_exporter").setLevel(
    logging.CRITICAL
)
logging.getLogger("opentelemetry.exporter.otlp.proto.http.metric_exporter").setLevel(
    logging.CRITICAL
)


async def main() -> None:
    all_ibm_tools = await MCPTool.from_client(sse_client("http://127.0.0.1:7777/sse"))
    ibm_tools = [tool for tool in all_ibm_tools if tool.name in {'ibmcloud_account_show'}]

    agent = RequirementAgent(
        name="MCP Agent",
        #llm=ChatModel.from_name("ollama:granite3.3:8b"),
        llm=BeeAIPlatformChatModel(),
        tools=[*ibm_tools],
        instructions="Specify JSON as an output format for the tool calls if possible.",
        middlewares=[GlobalTrajectoryMiddleware(included=[Tool, ChatModel])],
        requirements=[AskPermissionRequirement("ibmcloud_account_show")],
    )

    server = BeeAIPlatformServer()
    server.register(agent)
    await server.aserve()


if __name__ == "__main__":
    asyncio.run(main())
