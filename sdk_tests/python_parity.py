import unittest,random,cdcabi as c
class Parity(unittest.TestCase):
 def test_all(self):
    for i in range(108):self.assertEqual(c.crt_join(*c.crt_split(i)),i)
    self.assertTrue(c.compatible(256,64));self.assertFalse(c.compatible(768,0))
    r=random.Random(42)
    for n in range(1,257):
        x=[r.randrange(-128,128) for _ in range(n)];w=[r.randrange(-1,2) for _ in x];b=c.pack(w);y=sum(a*b for a,b in zip(x,w))
        self.assertEqual(c.matvec(x,b*2,2),[y,y]);self.assertEqual(c.tensor_nbytes(4,[2,n]),len(b)*2);self.assertTrue(c.tensor_validate(4,[2,n],b*2))
    with self.assertRaises(ValueError):c.tensor_validate(4,[2,6],bytes([196,0,196,1]))
    with self.assertRaises(ValueError):c.matvec([1],b"",1)
if __name__=="__main__":unittest.main()
