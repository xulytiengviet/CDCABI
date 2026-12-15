"""Optional local MCP stdio adapter; install mcp separately."""
from mcp.server.fastmcp import FastMCP
import cdcabi
mcp=FastMCP("CDCABI")
@mcp.tool()
def cdc_dot(x:list[int],w:list[int])->int:
    if len(x)>4096 or len(w)>4096:raise ValueError("limit")
    return cdcabi.dot(x,w)
@mcp.tool()
def cdc_version()->dict:
    return cdcabi.version()
if __name__=="__main__":mcp.run(transport="stdio")
