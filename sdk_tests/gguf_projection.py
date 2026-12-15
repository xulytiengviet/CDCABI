import unittest,tempfile,random
from pathlib import Path
from gguf import GGUFReader
from cdcabi.model import create,rows,run
from cdcabi.gguf_projection import export,load
class Test(unittest.TestCase):
 def test_roundtrip(self):
    rng=random.Random(42)
    with tempfile.TemporaryDirectory() as d:
      for m,n in [(1,1),(2,6),(5,17)]:
        p=Path(d)/f"{m}.gguf";w=[[rng.randrange(-1,2) for _ in range(n)] for _ in range(m)];obj=create(w)
        export(obj,p);self.assertEqual(load(p),obj)
        reader=GGUFReader(str(p));self.assertEqual(len(reader.tensors),1);t=reader.tensors[0]
        self.assertEqual(t.name,"cdc.weight");self.assertEqual(t.data.reshape(m,n).tolist(),w);del t,reader
        x=[rng.randrange(-128,128) for _ in range(n)];self.assertEqual(run(load(p),x),[sum(a*b for a,b in zip(x,r)) for r in w])
        bad=Path(d)/"bad.gguf";bad.write_bytes(p.read_bytes()[:-1])
        with self.assertRaises(ValueError):load(bad)
if __name__=="__main__":unittest.main()
