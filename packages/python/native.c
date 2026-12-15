#define PY_SSIZE_T_CLEAN
#include <Python.h>
#include "cdcabi.h"
static PyObject *err(int s){PyErr_Format(PyExc_ValueError,"CDC status %d",s);return NULL;}
static PyObject *pack(PyObject *self,PyObject *a){
 (void)self;char *t;Py_ssize_t n;if(!PyBytes_Check(a)||PyBytes_AsStringAndSize(a,&t,&n)<0){PyErr_SetString(PyExc_TypeError,"bytes required");return NULL;}
 PyObject *r=PyBytes_FromStringAndSize(NULL,(Py_ssize_t)cdc_t5_size((size_t)n));if(!r)return NULL;
 int s=cdc_t5_pack((const int8_t*)t,(size_t)n,(uint8_t*)PyBytes_AS_STRING(r),(size_t)PyBytes_GET_SIZE(r));if(s){Py_DECREF(r);return err(s);}return r;
}
static PyObject *unpack(PyObject *self,PyObject *args){
 (void)self;char *p;Py_ssize_t len,n;if(!PyArg_ParseTuple(args,"y#n",&p,&len,&n))return NULL;
 if(n<0||cdc_t5_size((size_t)n)!=(size_t)len)return err(CDC_CAPACITY);
 PyObject *r=PyBytes_FromStringAndSize(NULL,n);if(!r)return NULL;
 int s=cdc_t5_unpack((const uint8_t*)p,(size_t)len,(int8_t*)PyBytes_AS_STRING(r),(size_t)n);if(s){Py_DECREF(r);return err(s);}return r;
}
static PyObject *dot(PyObject *self,PyObject *args){
 (void)self;const char *x,*w;Py_ssize_t n,m;int32_t r;
 if(!PyArg_ParseTuple(args,"y#y#",&x,&n,&w,&m))return NULL;
 if(n!=m)return err(CDC_CAPACITY);
 int s=cdc_trit_dot_i8((const int8_t*)x,(const int8_t*)w,(size_t)n,&r);if(s)return err(s);return PyLong_FromLong(r);
}
static PyObject *pdot(PyObject *self,PyObject *args){
 (void)self;const char *x,*w;Py_ssize_t n,m;int32_t r;
 if(!PyArg_ParseTuple(args,"y#y#",&x,&n,&w,&m))return NULL;
 int s=cdc_t5_dot_i8((const int8_t*)x,(const uint8_t*)w,(size_t)m,(size_t)n,&r);if(s)return err(s);return PyLong_FromLong(r);
}
static PyObject *version(PyObject *self,PyObject *args){(void)self;(void)args;return Py_BuildValue("{sI:sK:ss}","interface",cdc_get_interface_version(),"capabilities",(unsigned long long)cdc_get_capabilities(),"backend",cdc_get_backend());}
static PyObject *matvec(PyObject *self,PyObject *args){
 (void)self;const char *x,*w;Py_ssize_t n,m,rows;
 if(!PyArg_ParseTuple(args,"y#y#n",&x,&n,&w,&m,&rows))return NULL;
 if(n<=0||rows<=0||n>16777215||rows>PY_SSIZE_T_MAX/(Py_ssize_t)sizeof(int32_t)|| (size_t)rows>(size_t)m/cdc_t5_size((size_t)n)|| (size_t)m!=(size_t)rows*cdc_t5_size((size_t)n))return err(CDC_CAPACITY);
 int32_t *y=PyMem_Malloc((size_t)rows*sizeof(*y));if(!y)return PyErr_NoMemory();
 int s=cdc_t5_matvec_i8((const int8_t*)x,(const uint8_t*)w,(size_t)m,(size_t)rows,(size_t)n,y,(size_t)rows);
 if(s){PyMem_Free(y);return err(s);}PyObject *r=PyList_New(rows);if(!r){PyMem_Free(y);return NULL;}
 for(Py_ssize_t i=0;i<rows;i++){PyObject *v=PyLong_FromLong(y[i]);if(!v){Py_DECREF(r);PyMem_Free(y);return NULL;}PyList_SET_ITEM(r,i,v);}PyMem_Free(y);return r;
}
static PyObject *tensor(PyObject *self,PyObject *args){
 (void)self;unsigned int dtype;PyObject *shape,*data=Py_None;
 if(!PyArg_ParseTuple(args,"IO|O",&dtype,&shape,&data))return NULL;
 PyObject *seq=PySequence_Fast(shape,"shape");if(!seq)return NULL;
 Py_ssize_t rank=PySequence_Fast_GET_SIZE(seq);uint64_t dims[8],n=0;if(rank<1||rank>8){Py_DECREF(seq);return err(CDC_INVALID);}
 for(Py_ssize_t i=0;i<rank;i++){PyObject *v=PySequence_Fast_GET_ITEM(seq,i);if(!PyLong_CheckExact(v)){Py_DECREF(seq);return err(CDC_RANGE);}dims[i]=PyLong_AsUnsignedLongLong(v);if(PyErr_Occurred()){Py_DECREF(seq);return NULL;}}
 Py_DECREF(seq);int s=cdc_tensor_nbytes(dtype,dims,(uint32_t)rank,&n);if(s)return err(s);
 if(data!=Py_None){char *b;Py_ssize_t len;if(PyBytes_AsStringAndSize(data,&b,&len)<0)return NULL;s=cdc_tensor_validate(dtype,dims,(uint32_t)rank,(const uint8_t*)b,(size_t)len);if(s)return err(s);}
 return PyLong_FromUnsignedLongLong(n);
}
static PyObject *crt(PyObject *self,PyObject *args){(void)self;int a,b=-1;uint8_t x,y;if(!PyArg_ParseTuple(args,"i|i",&a,&b))return NULL;
 if(b==-1){if(a<0||a>=108)return err(CDC_RANGE);if(cdc_crt_split((uint8_t)a,&x,&y))return err(CDC_RANGE);return Py_BuildValue("(ii)",(int)x,(int)y);}
 if(a<0||a>=4||b<0||b>=27||cdc_crt_join((uint8_t)a,(uint8_t)b,&x))return err(CDC_RANGE);return PyLong_FromLong(x);}
static PyMethodDef methods[]={{"pack",pack,METH_O,NULL},{"unpack",unpack,METH_VARARGS,NULL},{"dot",dot,METH_VARARGS,NULL},{"packed_dot",pdot,METH_VARARGS,NULL},{"version",version,METH_NOARGS,NULL},{"matvec",matvec,METH_VARARGS,NULL},{"tensor",tensor,METH_VARARGS,NULL},{"crt",crt,METH_VARARGS,NULL},{NULL,NULL,0,NULL}};
static struct PyModuleDef module={PyModuleDef_HEAD_INIT,"_native",NULL,-1,methods};
PyMODINIT_FUNC PyInit__native(void){return PyModule_Create(&module);}
