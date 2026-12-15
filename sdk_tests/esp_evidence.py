import unittest,tempfile,json,csv
from pathlib import Path
from tools.esp_evidence import integrate,summarize
class Test(unittest.TestCase):
 def test_meter(self):
    t=[(i/10,5,0.2) for i in range(11)]
    self.assertAlmostEqual(integrate(t)[1],1)
    with self.assertRaises(ValueError):integrate(t[:2])
    with self.assertRaises(ValueError):integrate(list(reversed(t)))
 def test_synthetic_fixture_not_hardware(self):
    with tempfile.TemporaryDirectory() as d:
      p=Path(d);(p/"fw").write_bytes(b"synthetic");logs=p/"logs";logs.mkdir()
      meta={"board":"synthetic unit test only","cpu_mhz":240,"psram_bytes":0,"idf_version":"fixture","temperature_c":25,"meter":"fixture","calibration_reference":"fixture","measurement_uncertainty_j":0.01,"commit":"0"*40}
      (p/"meta.json").write_text(json.dumps(meta))
      expected=sum((i*71%256-128)*(i%3-1) for i in range(512))
      with (p/"power.csv").open("w",newline="") as fd:
        w=csv.writer(fd);w.writerow(["boot","phase","time_s","voltage_v","current_a"])
        for i in range(10):
          boot=f"boot-{i+1:02}";r={"n":512,"iterations":1000,"dot":expected,"elapsed_us":1000000,"heap_before":10000,"heap_after":10000,"min_heap":9000}
          (logs/(boot+".log")).write_text(boot+"\nCDC_MEASURE "+json.dumps(r)+"\n")
          for phase,current in [("active",.2),("idle",.1)]:
            for j in range(11):w.writerow([boot,phase,j/10,5,current])
      report=summarize(p/"fw",logs,p/"power.csv",p/"meta.json")
      self.assertEqual(report["status"],"requires-independent-review");self.assertEqual(report["median_us"],1000);self.assertAlmostEqual(report["median_idle_adjusted_j"],.5)
      (logs/"boot-10.log").write_text((logs/"boot-01.log").read_text())
      with self.assertRaises(ValueError):summarize(p/"fw",logs,p/"power.csv",p/"meta.json")
if __name__=="__main__":unittest.main()
