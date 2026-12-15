import unittest,tempfile,random
from pathlib import Path
import numpy as np
from onnx.reference import ReferenceEvaluator
from adapters.model_formats import export_projection,import_projection
from cdcabi.model import create,rows,run
class Test(unittest.TestCase):
 def test_roundtrip(self):
    rng=random.Random(42)
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"p.onnx"
        for m,n in [(1,1),(2,6),(5,17),(9,33)]:
            w=[[rng.randrange(-1,2) for _ in range(n)] for _ in range(m)]
            export_projection(w,p);obj=import_projection(p);self.assertEqual(rows(obj),w);self.assertEqual(obj,create(w))
            ev=ReferenceEvaluator(str(p))
            for _ in range(16):
                x=[rng.randrange(-128,128) for _ in range(n)]
                self.assertEqual(ev.run(None,{"X":np.array([x],dtype=np.int8)})[0].tolist()[0],run(obj,x))
if __name__=="__main__":unittest.main()
