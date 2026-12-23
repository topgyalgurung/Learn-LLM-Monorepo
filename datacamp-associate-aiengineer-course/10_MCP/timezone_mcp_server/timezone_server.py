from mcp.server.fastmcp import FastMCP
import requests

# create MCP Server instance 
mcp = FastMCP("Timezone converter")

@mcp.tool
def convert_timezone(date_time: str, from_timezone: str, to_timezone: str )-> str:



@mcp.prompt(title = "timezone conversion")
def convert_timezone_prompt(user_input:str) -> str:
    return f"""you are a timezone conversion engine. 

your task is to:
1. extract the source datetime..

rules:
- if date is ambiguouis(e.g "next friday") resolve it relative to the provided datetime.
- if the input can not be resolved confidently seek clarification

User's timezone conversion request: {user_input}

"""


# resource 
@mcp.resource("file://location.txt")
def get_locations():
    try:
        with open("location.txt", 'r') as f:
            content = f.read()
        return content
    except FileNotFoundError:
        return "location.txt file not found"

if __name__=="__main__":
    mcp.run(transport="stdio")