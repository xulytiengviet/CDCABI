"""Limited model interoperability: ONNX integer projection and GGUF header inspection, not a model loader."""
import struct
from pathlib import Path
def gguf_header(path):
    p=Path(path)
    with p.open("rb") as f: h=f.read(24)
    if len(h)!=24 or h[:4]!=b"GGUF":raise ValueError("GGUF header")
    version,tensors,metadata=struct.unpack("<IQQ",h[4:])
    if version not in (2,3) or tensors>1_000_000 or metadata>1_000_000 or tensors+metadata>max(0,p.stat().st_size-24)//8:raise ValueError("GGUF bounds")
    return {"version":version,"tensors":tensors,"metadata":metadata,"scope":"header-only"}
def export_projection(weights,path):
    import onnx
    from onnx import helper as h, TensorProto as T
    rows=[list(row) for row in weights]
    if not rows or not rows[0] or any(len(row)!=len(rows[0]) or any(type(x) is not int or x not in (-1,0,1) for x in row) for row in rows):raise ValueError("weights")
    n=len(rows[0]);m=len(rows)
    if n>16777215:raise ValueError("accumulator bound")
    w=h.make_tensor("W",T.INT32,[n,m],[rows[j][i] for i in range(n) for j in range(m)])
    g=h.make_graph([h.make_node("Cast",["X"],["A"],to=T.INT32),h.make_node("MatMul",["A","W"],["Y"])],"cdc_i8_projection",[h.make_tensor_value_info("X",T.INT8,[1,n])],[h.make_tensor_value_info("Y",T.INT32,[1,m])],[w])
    model=h.make_model(g,opset_imports=[h.make_opsetid("",18)],ir_version=9);onnx.checker.check_model(model);onnx.save_model(model,path)
