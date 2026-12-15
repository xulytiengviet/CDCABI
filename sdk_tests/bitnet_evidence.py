import unittest
from runtime.bitnet_native import classify,generated_runs
class Test(unittest.TestCase):
 def test_perf(self):
    self.assertEqual(generated_runs("llama_perf_context_print: prompt eval time = 42 / 20 tokens"),0)
    self.assertEqual(classify(0,"answer","llama_perf_context_print: eval time = 12 / 7 runs"),("success",7))
    self.assertEqual(classify(0,"answer",""),("failed",0))
    self.assertEqual(classify(0," ","llama_perf_context_print: eval time = 12 / 7 runs"),("failed",7))
    self.assertEqual(classify(1,"answer","llama_perf_context_print: eval time = 12 / 7 runs"),("failed",7))
if __name__=="__main__":unittest.main()
