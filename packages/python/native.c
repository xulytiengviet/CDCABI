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
static PyMethodDef methods[]={{"pack",pack,METH_O,NULL},{"unpack",unpack,METH_VARARGS,NULL},{"dot",dot,METH_VARARGS,NULL},{"packed_dot",pdot,METH_VARARGS,NULL},{"version",version,METH_NOARGS,NULL},{NULL,NULL,0,NULL}};
static struct PyModuleDef module={PyModuleDef_HEAD_INIT,"_native",NULL,-1,methods};
PyMODINIT_FUNC PyInit__native(void){return PyModule_Create(&module);}
