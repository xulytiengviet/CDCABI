import os,unittest,random,subprocess,json,sys
import cdcabi as c
class Installed(unittest.TestCase):
 def test_vectors(self):
    self.assertEqual(c.version()["interface"],0x200)
    self.assertEqual(c.pack([1,0,-1,1,0]),bytes([196]))
    self.assertEqual(c.dot([8,2,5,1,3,7],[1,-1,0,1,-1,1]),11)
    self.assertEqual(c.base27_decode(c.base27_encode(c.ALPHABET)),c.ALPHABET)
 def test_random(self):
    r=random.Random(42)
    for n in range(257):
        w=[r.randrange(-1,2) for _ in range(n)];x=[r.randrange(-128,128) for _ in w]
        self.assertEqual(c.unpack(c.pack(w),n),w)
        self.assertEqual(c.packed_dot(x,c.pack(w)),sum(a*b for a,b in zip(x,w)))
 def test_invalid(self):
    for f in (lambda:c.pack([2]),lambda:c.pack([True]),lambda:c.unpack(b"\xff",5),lambda:c.unpack(b"\x01",1),lambda:c.dot([128],[1]),lambda:c.dot([1],[])):
        with self.assertRaises(ValueError):f()
 def test_cli(self):
    r=subprocess.check_output([sys.executable,"-m","cdcabi.cli","dot","8,2,5,1,3,7","1,-1,0,1,-1,1"])
    self.assertEqual(json.loads(r),11)
 @unittest.skipUnless(os.getenv("CDC_ORACLE"),"authorized oracle required")
 def test_oracle(self):
    o=os.environ["CDC_ORACLE"]
    for s in ("Việt Nam ở khu vực nào?","tôi yêu việt","a\u0301","A\x00🙂\r\n"):
        ir=c.encode(s,o);self.assertEqual(c.decode(ir,o),s)
    self.assertEqual(c.encode("Việt Nam ở khu vực nào?",o)["cvss"],"Vidf Nam ov ku vuch naol?")
if __name__=="__main__":unittest.main()
