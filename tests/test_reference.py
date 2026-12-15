import unittest
from reference import cdc as c

class Reference(unittest.TestCase):
    def test_base27(self):
        self.assertEqual(c.b27_decode(c.b27_encode(c.ALPHABET)),c.ALPHABET)
        self.assertEqual("".join("0" if t==0 else "+" if t==1 else "-" for t in c.b27_encode("toiy iwy vidf")),"+-000+-++++-+++-+++00++-++++0--++-0--0+")
    def test_crt(self):
        for x in range(108): self.assertEqual(c.crt_join(*c.crt_split(x)),x)
    def test_pack(self):
        for b in range(243): self.assertEqual(c.pack_t5(c.unpack_t5(bytes([b]),5)),bytes([b]))
        for n in range(20):
            ts=tuple(i%3-1 for i in range(n))
            self.assertEqual(c.unpack_t5(c.pack_t5(ts),n),ts)
        for b in range(243,256):
            with self.assertRaises(ValueError): c.unpack_t5(bytes([b]),5)
        with self.assertRaises(ValueError): c.unpack_t5(b"\x01",1)
        self.assertEqual(c.pack_t5([1,0,-1,1,0]),bytes([196]))
    def test_dot(self):
        self.assertEqual(c.dot_i8([8,2,5,1,3,7],[1,-1,0,1,-1,1]),11)
        self.assertEqual(c.dot_i8([-128],[-1]),128)
    def test_attention(self):
        q=k=[[1],[1],[1]]
        self.assertEqual(c.local_attention(q,k,[[1],[3],[9]],2),[[1.0],[2.0],[6.0]])
        self.assertEqual(c.local_attention(q,k,[[1],[3],[99]],2)[:2],[[1.0],[2.0]])
    def test_delta(self):
        s,y=c.delta_step([[0,0]],[1,0],[3],[1,0],1,1)
        self.assertEqual((s,y),([[3,0]],[3]))
        s,y=c.delta_step(s,[1,0],[5],[1,0],1,1)
        self.assertEqual((s,y),([[5,0]],[5]))
    def test_neural(self):
        self.assertEqual(c.structured_embedding([1,2],[3,4]),[4,6])
        self.assertAlmostEqual(c.rmsnorm([3,4])[0],3/(12.5+1e-6)**.5)
        self.assertAlmostEqual(c.gated_ffn([1],[[1]],[[1]],[[1]])[0],c.silu(1))
        self.assertEqual(c.masked_probs([0,100,0],[0,2]),{0:.5,2:.5})
    def test_diagram(self):
        self.assertAlmostEqual(c.dot([.9,.1,.4,.2],[.7,.3,.5,.1]),.88)
        v=[[1,.2,.6,.1],[.7,.1,.4,0],[.9,.3,.7,.2],[.8,.4,.5,.2],[.5,0,.3,.1]]
        for a,b in zip(c.linear([.35,.12,.30,.15,.08],list(zip(*v))),[.864,.232,.567,.133]): self.assertAlmostEqual(a,b)
if __name__=="__main__": unittest.main()
