
from fastmcp import Client
from CalculatorMCPServer import mcp
from fastmcp.client.transports import StdioTransport

client = Client(mcp)
print(f"client: {client}")

transport_stdio = StdioTransport(
    command="python",
    args=["stdio_server.py"]
)

# call tools 

async def call_add_tool(a: int, b: int):
    async with client:
        result = await client.call_tool("add", {"a": a, "b": b})
        return result


async def call_subtract_tool(a: int, b: int):
    async with client:
        result = await client.call_tool("subtract", {"a": a, "b": b})
        return result

# list tools 

async def list_tools():
    async with client:
        tools = await client.list_tools()
        print("Available tools:\n")
        for tool in tools:
            print(f"Tool name -> {tool.name}: {tool.description}\n")
            # print(tool.inputSchema)
            # print(tool.outputSchema)
        # print("first tool object: ",tools[0])
        

# call resource 

async def call_resource(name):
    async with client:
        result = await client.read_resource(f"file:///endpoint/{name}")
        return result

async def call_resource2(name):
    async with client:
        result = await client.read_resource(f"file://endpoint2/{name}")
        return result

# call prompt

async def call_prompt(code):
    async with client:

        result = await client.get_prompt("review_code", {"code": code})
        return result