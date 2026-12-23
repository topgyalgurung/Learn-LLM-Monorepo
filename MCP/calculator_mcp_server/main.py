
import asyncio

from utils import make_dir
from utils import test_port
from mcp_client import call_add_tool
from mcp_client import call_subtract_tool
from mcp_client import list_tools
from mcp_client import call_resource, call_resource2
from mcp_client import call_prompt

from CalculatorMCPServer import mcp

PORT = 8000

async def main():
    make_dir()
    print(f"Port {PORT} is available: {not test_port()}")

    # runs the server concurrently without blocking 
    server_task = asyncio.create_task(mcp.run_http_async(port=PORT))
    print(f"HTTP MCP Server started in background on port {PORT}")
    # await mcp.run_http_async(port=PORT)

    response = await call_add_tool(4,5)
     
    # The actual answer/data
    print("\nResult Data .data :")
    print(response.data)  # 9

    # Content (text format)
    print("\nContent (as text):")
    print(response.content[0].text)  # "9"

    # Structured content (as dictionary)
    print("\nStructured Content:")
    print(response.structured_content) 

    sub_response = await call_subtract_tool(4, 5)
    print(sub_response.content[0].text) 

    list_response = await list_tools()
    print(list_response)

    response = await call_resource("README.txt")
    print(response[0].text)

    response = await call_resource2("random.txt")
    resource = response[0]

    print(f"uri:      {resource.uri}")
    print(f"mimeType: {resource.mimeType}")
    print(f"meta:     {resource.meta}")
    print(f"text:     {resource.text}")

    response = await call_prompt("CODE TO BE REVIEWED")
    message=response.messages[0]
    print(f"\nPrompt Role:{message.role}")
    print(f"Prompt Content:{message.content.text}")

    # Keep the program running until the server stops
    await server_task

if __name__=="__main__":
     asyncio.run(main())