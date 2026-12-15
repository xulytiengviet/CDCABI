"""Bounded local REST v1; token required. Do not expose to network."""
import json,os,hmac
from http.server import BaseHTTPRequestHandler,HTTPServer
from services.operations import dispatch,OPS
MAX_BYTES=65536
class Handler(BaseHTTPRequestHandler):
 def setup(self):
    super().setup();self.connection.settimeout(5)
 def reply(self,status,obj):
    body=json.dumps(obj).encode();self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.send_header("Cache-Control","no-store");self.end_headers();self.wfile.write(body)
 def auth(self):
    token=getattr(self.server,"cdc_token","")
    return bool(token) and hmac.compare_digest(self.headers.get("Authorization","").encode(),("Bearer "+token).encode())
 def do_GET(self):
    if not self.auth():return self.reply(401,{"error":"authorization"})
    if self.path in ("/version","/v1/version"):self.reply(200,dispatch("version",{}))
    else:self.reply(404,{"error":"route"})
 def do_POST(self):
    if not self.auth():return self.reply(401,{"error":"authorization"})
    op="dot" if self.path=="/dot" else self.path.removeprefix("/v1/") if self.path.startswith("/v1/") else ""
    if op not in OPS:return self.reply(404,{"error":"route"})
    try:
        n=int(self.headers.get("Content-Length","-1"))
        if not 0<=n<=MAX_BYTES or self.headers.get("Transfer-Encoding") or len(self.headers.get_all("Content-Length",[]))!=1 or self.headers.get_content_type()!="application/json":raise ValueError("length/type")
        b=self.rfile.read(n)
        if len(b)!=n:raise ValueError("truncated")
        a=json.loads(b);self.reply(200,{"result":dispatch(op,a)})
    except (ValueError,TypeError,OSError,KeyError,OverflowError,RecursionError):self.reply(400,{"error":"invalid input"})
def main():
    token=os.environ.get("CDC_API_TOKEN","")
    if len(token)<32:raise SystemExit("Set CDC_API_TOKEN >=32 characters")
    s=HTTPServer(("127.0.0.1",8765),Handler);s.cdc_token=token;s.serve_forever()
if __name__=="__main__":main()
