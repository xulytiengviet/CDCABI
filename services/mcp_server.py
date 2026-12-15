"""Local stdio MCP. Parent process controls access; no network listener."""
from mcp.server.fastmcp import FastMCP
from services.operations import dispatch,OPS
mcp=FastMCP("CDCABI")
@mcp.tool()
def cdc_dot(x:list[int],w:list[int])->int:return dispatch("dot",{"x":x,"w":w})
@mcp.tool()
def cdc_version()->dict:return dispatch("version",{})
@mcp.tool()
def cdc_compute(operation:str,arguments:dict)->dict:
    if operation not in OPS:raise ValueError("operation")
    return {"result":dispatch(operation,arguments)}
if __name__=="__main__":mcp.run(transport="stdio")
