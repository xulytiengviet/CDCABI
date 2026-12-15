"""CDC-0.1 scalar reference; mathematical primitives, not a trained model."""
import math

ALPHABET = "abcdefghijklmnopqrstuvwxyz "

def b27_encode(text):
    return tuple(t for c in text for t in tryte(ALPHABET.index(c)))

def tryte(d):
    if not isinstance(d,int) or not 0 <= d < 27:
        raise ValueError("digit")
    return d//9-1, (d%9)//3-1, d%3-1

def b27_decode(ts):
    ts=tuple(ts)
    if len(ts)%3 or any(t not in (-1,0,1) for t in ts):
        raise ValueError("trits")
    return "".join(ALPHABET[9*(a+1)+3*(b+1)+c+1] for a,b,c in zip(ts[::3],ts[1::3],ts[2::3]))

def crt_split(x):
    if not 0<=x<108: raise ValueError("CRT")
    return x%4,x%27

def crt_join(a,b):
    if not 0<=a<4 or not 0<=b<27: raise ValueError("CRT")
    return (81*a+28*b)%108

def pack_t5(ts):
    ts=tuple(ts)
    if any(t not in (-1,0,1) for t in ts): raise ValueError("trit")
    return bytes(sum((t+1)*3**(4-j) for j,t in enumerate(ts[i:i+5])) for i in range(0,len(ts),5))

def unpack_t5(data,n):
    if n<0 or len(data)!=(n+4)//5 or any(b>242 for b in data): raise ValueError("length or byte")
    digits=tuple((b//(3**p))%3-1 for b in data for p in range(4,-1,-1))
    if any(t!=-1 for t in digits[n:]): raise ValueError("padding")
    return digits[:n]

def dot_i8(x,w):
    if len(x)!=len(w) or len(x)>16777215: raise ValueError("shape")
    if any(not isinstance(a,int) or not -128<=a<=127 for a in x) or any(t not in (-1,0,1) for t in w): raise ValueError("dtype")
    return sum(a*b for a,b in zip(x,w))

def dot(a,b):
    if len(a)!=len(b) or not a: raise ValueError("shape")
    return sum(x*y for x,y in zip(a,b))

def structured_embedding(*vectors):
    if not vectors or not vectors[0] or any(len(v)!=len(vectors[0]) for v in vectors): raise ValueError("shape")
    return [sum(items) for items in zip(*vectors)]

def softmax(x):
    if not x or not all(math.isfinite(a) for a in x): raise ValueError("scores")
    m=max(x); e=[math.exp(a-m) for a in x]; s=sum(e)
    return [a/s for a in e]

def local_attention(q,k,v,window):
    n=len(q)
    if not n or len(k)!=n or len(v)!=n or window<1: raise ValueError("shape")
    dk=len(q[0]); dv=len(v[0])
    if not dk or not dv or any(len(a)!=dk for a in list(q)+list(k)) or any(len(a)!=dv for a in v): raise ValueError("shape")
    out=[]
    for t in range(n):
        start=max(0,t-window+1)
        a=softmax([dot(q[t],k[j])/math.sqrt(dk) for j in range(start,t+1)])
        out.append([sum(a[j-start]*v[j][i] for j in range(start,t+1)) for i in range(dv)])
    return out

def delta_step(state,k,v,q,alpha,beta):
    if not 0<=alpha<=1 or not 0<=beta<=1 or len(q)!=len(k) or not k or not v or len(state)!=len(v) or any(len(row)!=len(k) for row in state): raise ValueError("shape/gate")
    b=[[alpha*x for x in row] for row in state]
    s=[[x+beta*(target-dot(row,k))*ki for x,ki in zip(row,k)] for row,target in zip(b,v)]
    return s,[dot(row,q) for row in s]

def rmsnorm(x,eps=1e-6):
    if not x or eps<=0: raise ValueError("shape/epsilon")
    scale=math.sqrt(sum(a*a for a in x)/len(x)+eps)
    return [a/scale for a in x]

def linear(x,w):
    if not w: raise ValueError("shape")
    return [dot(x,row) for row in w]

def silu(x):
    return x/(1+math.exp(-x)) if x>=0 else x*math.exp(x)/(1+math.exp(x))

def gated_ffn(x,wg,wu,wd):
    g=linear(x,wg); u=linear(x,wu)
    if len(g)!=len(u): raise ValueError("shape")
    return linear([silu(a)*b for a,b in zip(g,u)],wd)

def masked_probs(logits,allowed):
    ids=sorted(set(allowed))
    if not ids or ids[0]<0 or ids[-1]>=len(logits): raise ValueError("mask")
    return dict(zip(ids,softmax([logits[i] for i in ids])))
