from fastmcp import FastMCP
from tools import register_tools
from resource import register_resources
from prompt import register_prompts

mcp = FastMCP(
    name="CalculatorMCPServer",
    instructions="""
        This server provides data analysis tools.
        Call get_average() to analyze numerical data.
    """)
print('mcp object',mcp)


register_tools(mcp)
register_resources(mcp)
register_prompts(mcp)

# initializes MCP Server to listen on stdin/stdout
if __name__=="__main__":
    mcp.run()

    






