from fastmcp import Client
from fastmcp.client.transports import StdioTransport
import asyncio

# In an async context manager, convert and print the tools
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

transport_stdio = StdioTransport(
    command="python",
    args=["stdio_server.py"]
)

stdio_transport_client = Client(transport_stdio)
print(stdio_transport_client)

async def test_client(client: Client, a: int, b: int):
    async with client:
        tools = await client.list_tools()
        result = await client.call_tool("add", {"a": a, "b": b})
        return result

async def main():
    response = await test_client(stdio_transport_client, 4, 5)
    print(response.content[0].text)



if __name__=="__main__":
     asyncio.run(main())