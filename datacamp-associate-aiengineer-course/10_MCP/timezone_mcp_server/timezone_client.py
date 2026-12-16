from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import sys

# tools 

async def get_tools_from_mcp():
    #define server parameters
    params = StdioServerParameters(command=sys.executable, args=["timezone_server.py"])

    # Connect to the MCP Server and open a session
    async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            # initialize the session
            await session.initialize()

            # ask the server what tools it provides
            response = await session.list_tools()


async def call_mcp_tool(tool_name:str, arguments: dict) -> str:
    params = StdioServerParameters(command=sys.executable, args=["timezone_server.py"])
    
    async with stdio_client(params) as (reader, writer):
         async with ClientSession(reader, writer) as session:
                # initialize the session
                await session.initialize()

                result = await session.call_tool(tool_name, arguments)

                text_context = result.content[0].text

                print(f"Conversion result:{text_context}")
                return str(text_context)
         
# prompts 

async def list_prompts():
    """List all available prompts from the mcp server """
    params = StdioServerParameters(command=sys.executable, args=["timezone_server.py"])
    
    async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as session:
                # initialize the session
                await session.initialize()

                # list avaialble prompts
                prompts = await session.list_prompts()
                print(f"Available prompts: {[p.name for p in prompts.prompts]}")

async def read_prompt(user_input:str, prompt_name: str = "convert_timezone_prompt") -> str:
    params = StdioServerParameters(command=sys.executable, args=["timezone_server.py"])
    
    async with stdio_client(params) as (reader, writer):
          async with ClientSession(reader, writer) as session:
               await session.initialize()

               prompts = await session.list_prompts()

               if prompts.prompts:
                    prompt = await session.get_prompt(prompt_name, arguments={"timezone_request": user_input})
                    print(f"Prompt result: {prompt.messages[0].content.text}")

                return prompt.messages[0].content.text


# resources 

async def list_resources():
     """list all available resources from the MCP Server"""
     params = StdioServerParameters(command=sys.executable, args=["timezone_server.py"])

     async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()

            response = await session.list_resources()

            print("Available resources: ")
            for resource in response.resources:
                 print(f"- {resource.ur}")
                 print(f" Name: {resource.name}")
                 print(f" Description:{resource.description} ")

            return response.resources

async def read_resource(resource_uri: str):
     """Read a specific resource by URI"""
     params = StdioServerParameters(command=sys.executable, args=["timezone_server.py"])
     
     async with stdio_client(params) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()

            print(f"Reading resource: {resource_uri}")
            resource_content = await session.read_resource(resource_uri)

            for content in resource_content.contents:
                 print(f"\nContent ({content.mimeType}):")
                 print(content.text)

print(asyncio.run(list_prompts))
print(asyncio.run(read_prompt(user_input="It is 9:50 am in the UK in January. what time is it in lisbon, portugal")))
print(asyncio.run(list_resources))
print(asyncio.run(read_resource("file://locations.txt")))