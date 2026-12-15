export function verify(w){
 const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("mismatch "+JSON.stringify(a));};
 const bad=fn=>{let failed=false;try{fn();}catch{failed=true;}if(!failed)throw Error("invalid accepted");};
 eq(w.version().interface,512);eq(w.compatible(256,64n),true);eq(w.compatible(768,0n),false);
 const alphabet="abcdefghijklmnopqrstuvwxyz ";eq(w.base27Decode(w.base27Encode(alphabet)),alphabet);
 for(let x=0;x<108;x++)eq(w.crtJoin(...w.crtSplit(x)),x);
 for(let n=0;n<512;n++){const x=Array.from({length:n},(_,i)=>(i*71+n*13)%256-128),t=x.map((_,i)=>(i*17+n)%3-1),b=w.pack(t),y=x.reduce((s,v,i)=>s+v*t[i],0);eq([...w.unpack(b,n)],t);eq(w.dot(x,t),y);eq(w.packedDot(x,b),y);if(n)eq([...w.matvec(x,[...b,...b],2)],[y,y]);}
 eq(w.tensorNbytes(4,[2,6]).toString(),"4");eq(w.tensorValidate(4,[2,6],[196,0,196,0]),true);
 bad(()=>w.tensorValidate(4,[2,6],[196,0,196,1]));bad(()=>w.unpack([255],5));bad(()=>w.unpack([1],1));bad(()=>w.dot([128],[1]));bad(()=>w.base27Encode("Việt"));bad(()=>w.crtJoin(4,0));bad(()=>w.tensorNbytes(3,[Number.MAX_SAFE_INTEGER,Number.MAX_SAFE_INTEGER]));
 const a=new Int8Array(2000000);eq(w.dot(a,a),0);eq(w.dot([2,-3],[1,-1]),5);
 return "WASM full numerical surface PASS";
}
