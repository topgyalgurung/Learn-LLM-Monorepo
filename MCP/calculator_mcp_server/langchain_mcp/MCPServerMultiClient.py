from langchain_core.messages import HumanMessage, AIMessage, ToolMessage
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

import asyncio
import sys
from dotenv import load_dotenv
from pathlib import Path

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

llm = ChatOpenAI(
    model="gpt-6-luna",
    reasoning_effort="none",
)

PORT=8000

client = MultiServerMCPClient(
    {
        "stdio-client": {
            "command": sys.executable,
            "args": [str(Path(__file__).resolve().parent.parent / "stdio_server" / "stdio_server.py")],
            "transport": "stdio"
        },
        "http-client": {
            "url": f"http://127.0.0.1:{PORT}/mcp",
            "transport": "streamable_http"
        }
    }
)


async def main():
    tools = await client.get_tools()
    [tool.name for tool in tools]

    agent = create_react_agent(
        model=llm,
        tools=tools
    )
    agent_response = await agent.ainvoke({"messages": "whats 8 + 7? use tools"})

    for i in agent_response['messages']:
        if isinstance(i, HumanMessage):
            message_type = "HUMAN"
        elif isinstance(i, AIMessage):
            message_type = "AI"
        elif isinstance(i, ToolMessage):
            message_type = "TOOL"
        else:
            message_type = "OTHER"

        if i.content == '':
            i.content = "tool call"
        
        print(f"[{message_type}] {i.content}")



if __name__ == "__main__":
    asyncio.run(main())
