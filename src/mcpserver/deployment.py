from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Server")

@mcp.tool()
def add(x: int, y: int) -> int:
    """
    Adds two integers.
    """
    return x + y