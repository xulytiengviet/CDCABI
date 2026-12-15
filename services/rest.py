"""Local-only bounded JSON service; not a public authenticated API."""
import json
from http.server import BaseHTTPRequestHandler,HTTPServer
import cdcabi
MAX_BYTES=65536
class Handler(BaseHTTPRequestHandler):
 def reply(self,status,obj):
    body=json.dumps(obj).encode();self.send_response(status);self.send_header("Content-Type","application/json");self.send_header("Content-Length",str(len(body)));self.end_headers();self.wfile.write(body)
 def do_GET(self):
    if self.path=="/version":self.reply(200,cdcabi.version())
    else:self.reply(404,{"error":"route"})
 def do_POST(self):
    if self.path!="/dot":return self.reply(404,{"error":"route"})
    try:
        n=int(self.headers.get("Content-Length","-1"))
        if not 0<=n<=MAX_BYTES or self.headers.get("Transfer-Encoding"):raise ValueError("length")
        self.connection.settimeout(5);a=json.loads(self.rfile.read(n))
        if not isinstance(a,dict) or not isinstance(a.get("x"),list) or not isinstance(a.get("w"),list):raise ValueError("shape")
        self.reply(200,{"result":cdcabi.dot(a["x"],a["w"])})
    except (ValueError,TypeError,OSError):self.reply(400,{"error":"invalid input"})
def main():HTTPServer(("127.0.0.1",8765),Handler).serve_forever()
if __name__=="__main__":main()
