"""
langchain tools with HTTP MCP Servers

"""

import asyncio
from pathlib import Path
from dotenv import load_dotenv

from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from mcp import ClientSession

from mcp.client.streamable_http import streamablehttp_client
# from utils import print_stream_info

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

llm = ChatOpenAI(
    model="gpt-6-luna",
    reasoning_effort="none",
)

PORT=8000

async def main():
    # to use mcp tools with langchain agent, establish connection and initialize session
    async with streamablehttp_client(f"http://127.0.0.1:{PORT}/mcp") as (read, write, _sid):
                # print_stream_info(read, write, _sid, verbose=True)
        
                async with ClientSession(read, write) as session:
                    await session.initialize()
                    
                    # Load LangChain tools from the LIVE MCP session
                    # convert mcp tools into langchain compatible format
                    tools = await load_mcp_tools(session)
                    
                    # Build the agent WHILE the session is still open
                    agent = create_react_agent(
                        model=llm,
                        tools=tools,
                    )
                    agent_response = await agent.ainvoke({"messages": "Use the add tool to add 2 and 1 and let me know if you used a tool."})
                    print(agent_response['messages'][-1].content)

if __name__=="__main__":
     asyncio.run(main())
