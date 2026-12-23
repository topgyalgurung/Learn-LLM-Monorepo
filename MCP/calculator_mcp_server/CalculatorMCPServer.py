from fastmcp import FastMCP
from tools import register_tools

mcp = FastMCP(
    name="CalculatorMCPServer",
    instructions="""
        This server provides data analysis tools.
        Call get_average() to analyze numerical data.
    """)
print('mcp object',mcp)


register_tools(mcp)
# register_resources(mcp)
# register_prompt(mcp)

if __name__=="__main__":
    mcp.run()
    






