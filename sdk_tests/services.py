import asyncio,json,threading,unittest,urllib.request,urllib.error,sys
from http.server import HTTPServer
from services.rest import Handler
class Service(unittest.TestCase):
 def test_rest(self):
    s=HTTPServer(("127.0.0.1",0),Handler);s.cdc_token="test-token-012345678901234567890123";t=threading.Thread(target=s.serve_forever,daemon=True);t.start()
    url="http://127.0.0.1:"+str(s.server_port)
    def post(op,x,auth=True):
        h={"Content-Type":"application/json"}
        if auth:h["Authorization"]="Bearer "+s.cdc_token
        with urllib.request.urlopen(urllib.request.Request(url+"/v1/"+op,data=json.dumps(x).encode(),headers=h),timeout=5) as r:return json.load(r)["result"]
    try:
        self.assertEqual(post("dot",{"x":[2,-3],"w":[1,-1]}),5)
        self.assertEqual(post("pack",{"trits":[1,0,-1,1,0]}),[196])
        self.assertEqual(post("unpack",{"bytes":[196],"n":5}),[1,0,-1,1,0])
        self.assertEqual(post("crt-join",{"a":3,"b":26}),107)
        self.assertEqual(post("tensor-size",{"dtype":4,"shape":[2,6]}),4)
        for args,code in [(("dot",{"x":[1],"w":[2]}),400),(("dot",{"x":[2],"w":[1]},False),401),(("dot",{"x":[0]*4097,"w":[0]*4097}),400)]:
            with self.assertRaises(urllib.error.HTTPError) as e:post(*args)
            self.assertEqual(e.exception.code,code)
    finally:s.shutdown();s.server_close();t.join()
 def test_mcp(self):
    from mcp import ClientSession,StdioServerParameters
    from mcp.client.stdio import stdio_client
    async def run():
        async with stdio_client(StdioServerParameters(command=sys.executable,args=["-m","services.mcp_server"])) as (r,w):
            async with ClientSession(r,w) as session:
                await session.initialize();tools=await session.list_tools()
                self.assertIn("cdc_compute",[x.name for x in tools.tools])
                result=await session.call_tool("cdc_dot",{"x":[2,-3],"w":[1,-1]})
                self.assertFalse(result.isError);self.assertTrue(any("5" in getattr(x,"text","") for x in result.content))
                result=await session.call_tool("cdc_compute",{"operation":"pack","arguments":{"trits":[1,0,-1,1,0]}})
                self.assertFalse(result.isError);self.assertTrue(any("196" in getattr(x,"text","") for x in result.content))
    asyncio.run(asyncio.wait_for(run(),30))
if __name__=="__main__":unittest.main()
