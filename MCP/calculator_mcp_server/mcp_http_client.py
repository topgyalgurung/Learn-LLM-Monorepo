
"""
Converting an MCP tool to a LangChain 

"""

from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from mcp import ClientSession
llm = "openai:gpt-6-luna"

from mcp.client.streamable_http import streamablehttp_client

from fastmcp.client.transports import StreamableHttpTransport
from fastmcp import Client
from utils import print_stream_info
import asyncio

PORT = 8000

transport_http = StreamableHttpTransport(
    url=f"http://127.0.0.1:{PORT}/mcp")

http_client = Client(transport_http)

print('http_client',http_client )

async def test_client_http(client: Client, a: int, b: int)->int:
    async with client:  
        result = await client.call_tool("add", {"a": a, "b": b})
        return result

async def get_tool_list(client: Client):
    async with client:
        abstools = await client.list_tools()
        return  abstools
    
async def main():
    response = await test_client_http(http_client, 4, 5)
    print(response.content[0].text)

    tool_list = await get_tool_list(http_client)
    print(tool_list)

    async with streamablehttp_client(f"http://127.0.0.1:{PORT}/mcp") as (read, write, _sid):
            print_stream_info(read, write, _sid, verbose=True)
    
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                # Load LangChain tools from the LIVE MCP session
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