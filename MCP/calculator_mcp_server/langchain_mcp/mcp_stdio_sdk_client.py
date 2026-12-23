# In an async context manager, convert and print the tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from dotenv import load_dotenv

from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI
from mcp import ClientSession
llm = "openai:gpt-6-luna"

load_dotenv(Path(__file__).resolve().parent.parent / ".env", override=True)

llm = ChatOpenAI(
    model="gpt-6-luna",
    reasoning_effort="none",
)


# Configure the STDIO server parameters
server_params = StdioServerParameters(
    command="python",
    args=["stdio_server.py"],
)

async def main():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize the connection
            await session.initialize()

            # Get tools
            tools = await load_mcp_tools(session)

            agent = create_react_agent(
                model=llm,
                tools=tools,
            )

            agent_response = await agent.ainvoke(
                {"messages": "Use the add tool to add 2 and 1 ."}
            )
            print(agent_response['messages'][-1].content)

