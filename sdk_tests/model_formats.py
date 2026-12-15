import tempfile,struct,unittest
from pathlib import Path
import numpy as np
from onnx.reference import ReferenceEvaluator
from adapters.model_formats import gguf_header,export_projection
class Model(unittest.TestCase):
 def test_projection(self):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"projection.onnx";export_projection([[1,-1,0,1,-1,1]],p)
        y=ReferenceEvaluator(str(p)).run(None,{"X":np.array([[8,2,5,1,3,7]],dtype=np.int8)})[0]
        self.assertEqual(y.tolist(),[[11]])
 def test_header(self):
    with tempfile.TemporaryDirectory() as d:
        p=Path(d)/"x.gguf";p.write_bytes(b"GGUF"+struct.pack("<IQQ",3,0,0));self.assertEqual(gguf_header(p)["version"],3)
        p.write_bytes(b"GGUF"+struct.pack("<IQQ",3,99999999,0))
        with self.assertRaises(ValueError):gguf_header(p)
if __name__=="__main__":unittest.main()
