import unittest,tempfile,subprocess,sys,json
from pathlib import Path
class CLI(unittest.TestCase):
 def call(self,*args,ok=True):
    p=subprocess.run([sys.executable,"-m","cdcabi.cli",*map(str,args)],capture_output=True,text=True,timeout=30)
    if ok:self.assertEqual(p.returncode,0,p.stderr);return json.loads(p.stdout)
    self.assertNotEqual(p.returncode,0)
 def test_commands(self):
    self.assertTrue(self.call("audit")["pass"])
    self.assertEqual(self.call("bench","--n",32,"--reps",3)["n"],32)
    with tempfile.TemporaryDirectory() as d:
      a=Path(d)/"rows.json";b=Path(d)/"model.cdcp";c=Path(d)/"back.json"
      a.write_text("[[1,-1],[0,1]]")
      self.call("convert",a,b,"--to","cdc");self.assertTrue(self.call("validate",b)["valid"])
      self.assertEqual(self.call("inspect",b)["shape"],[2,2]);self.assertEqual(self.call("run",b,"2,-3"),[5,-3])
      self.call("convert",b,c,"--to","json");self.assertEqual(json.loads(a.read_text()),json.loads(c.read_text()))
      g=Path(d)/"weights.gguf";self.call("convert",b,g,"--to","gguf");self.assertEqual(self.call("run",g,"2,-3"),[5,-3])
      self.call("convert",a,b,"--to","cdc",ok=False)
      x=json.loads(b.read_text());x["sha256"]="0"*64;b.write_text(json.dumps(x));self.call("validate",b,ok=False)
if __name__=="__main__":unittest.main()
