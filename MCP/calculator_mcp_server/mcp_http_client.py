from fastmcp.client.transports import StreamableHttpTransport
from fastmcp import Client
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

if __name__=="__main__":
     asyncio.run(main())