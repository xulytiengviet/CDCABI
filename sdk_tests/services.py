import asyncio,json,threading,unittest,urllib.request,urllib.error,sys
from http.server import HTTPServer
from services.rest import Handler
class Service(unittest.TestCase):
 def test_rest(self):
    s=HTTPServer(("127.0.0.1",0),Handler);t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
    url="http://127.0.0.1:"+str(s.server_port)+"/dot"
    def post(x):return urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(x).encode(),headers={"Content-Type":"application/json"}),timeout=5)
    try:
        with post({"x":[8,2,5,1,3,7],"w":[1,-1,0,1,-1,1]}) as r:self.assertEqual(json.load(r)["result"],11)
        with self.assertRaises(urllib.error.HTTPError):post({"x":[1],"w":[2]})
    finally:s.shutdown();s.server_close();t.join()
 def test_mcp(self):
    from mcp import ClientSession,StdioServerParameters
    from mcp.client.stdio import stdio_client
    async def run():
        async with stdio_client(StdioServerParameters(command=sys.executable,args=["-m","services.mcp_server"])) as (r,w):
            async with ClientSession(r,w) as session:
                await session.initialize();tools=await session.list_tools()
                self.assertIn("cdc_dot",[x.name for x in tools.tools])
                result=await session.call_tool("cdc_dot",{"x":[2,-3],"w":[1,-1]})
                self.assertFalse(result.isError);self.assertTrue(any("5" in getattr(x,"text","") for x in result.content))
    asyncio.run(asyncio.wait_for(run(),30))
if __name__=="__main__":unittest.main()
