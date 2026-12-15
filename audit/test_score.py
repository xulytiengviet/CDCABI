import json,unittest
from pathlib import Path
from audit.score import score
class Audit(unittest.TestCase):
 def test_missing(self):
    r=json.loads(Path("audit/rubric.json").read_text());s=score(r,{})
    self.assertFalse(s["pass"]);self.assertTrue(all(x["score"]==0 for x in s["tracks"].values()))
 def test_threshold(self):
    r={"threshold":90,"tracks":{"x":[{"evidence":"a","points":95,"mandatory":False},{"evidence":"b","points":5,"mandatory":True}]}}
    s=score(r,{"a":{"result":"success"}});self.assertEqual(s["tracks"]["x"]["score"],95);self.assertFalse(s["pass"])
    self.assertTrue(score(r,{"a":{"result":"success"},"b":{"result":"success"}})["pass"])
if __name__=="__main__":unittest.main()
