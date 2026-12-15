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

def import_projection(path):
    """Accept only exact graph family exported here; reject other graphs."""
    import onnx
    from onnx import numpy_helper,TensorProto as T
    if Path(path).stat().st_size>16*1024*1024:raise ValueError("size")
    m=onnx.load_model(path,load_external_data=False);g=m.graph
    if any(t.data_location==T.EXTERNAL or t.external_data for t in g.initializer):raise ValueError("external tensor")
    onnx.checker.check_model(m)
    if len(g.node)!=2 or len(g.initializer)!=1 or len(g.input)!=1 or len(g.output)!=1 or len(g.sparse_initializer) or len(m.functions):raise ValueError("unsupported graph")
    a,b=g.node;w=g.initializer[0]
    if (a.domain or b.domain or a.op_type!="Cast" or b.op_type!="MatMul" or list(a.input)!=["X"] or list(a.output)!=["A"] or list(b.input)!=["A","W"] or list(b.output)!=["Y"] or len(a.attribute)!=1 or a.attribute[0].name!="to" or a.attribute[0].i!=T.INT32 or len(b.attribute) or w.name!="W" or w.data_type!=T.INT32):raise ValueError("unsupported semantics")
    if len(w.dims)!=2 or not all(x>0 for x in w.dims) or w.dims[0]*w.dims[1]>1000000:raise ValueError("shape")
    if g.input[0].name!="X" or g.output[0].name!="Y" or g.input[0].type.tensor_type.elem_type!=T.INT8 or g.output[0].type.tensor_type.elem_type!=T.INT32:raise ValueError("IO")
    if [x.dim_value for x in g.input[0].type.tensor_type.shape.dim]!=[1,w.dims[0]] or [x.dim_value for x in g.output[0].type.tensor_type.shape.dim]!=[1,w.dims[1]]:raise ValueError("IO shape")
    rows=numpy_helper.to_array(w).T.tolist()
    from cdcabi.model import create
    return create(rows)
