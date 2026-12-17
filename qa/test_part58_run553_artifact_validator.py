import csv, json, tempfile, unittest, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))
from part58_run553_artifact_validator import validate

class Run553ArtifactValidatorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.u, self.p, self.j = (self.root/"universe.csv", self.root/"predictions.csv", self.root/"metrics.json")
        self.fields = ["CUT_OFF","SYMBOL","FUT1_HIGH_PCT","FUT3_HIGH_PCT","FUT5_HIGH_PCT"]
        self.urows = [
          dict(CUT_OFF="2026-01-01",SYMBOL="AAA",FUT1_HIGH_PCT="",FUT3_HIGH_PCT="1.0",FUT5_HIGH_PCT="19.999999999999996"),
          dict(CUT_OFF="2026-01-01",SYMBOL="BBB",FUT1_HIGH_PCT="6.0",FUT3_HIGH_PCT="11.0",FUT5_HIGH_PCT="20.000000000000000")]
        self.prows = [dict(self.urows[1])]
        self.write(self.u,self.urows); self.write(self.p,self.prows)
        self.j.write_text(json.dumps({m:{k:1.0 for k in ("T5_H1","T10_H3","T20_H5")} for m in ("precision","recall","base_rate")}))

    def tearDown(self): self.tmp.cleanup()
    def write(self,path,rows):
        with path.open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=self.fields); w.writeheader(); w.writerows(rows)

    def test_decimal_threshold_boundary_not_rounded_up(self):
        x=validate(self.u,self.p,self.j)
        self.assertEqual(x["targets"][2]["universe_positives"],1)
        self.assertEqual(x["targets"][2]["tp"],1)
        self.assertEqual(x["targets"][0]["censored_unknown_rows"],1)

    def test_duplicate_composite_key_rejected(self):
        self.write(self.u,self.urows+[dict(self.urows[0])])
        with self.assertRaisesRegex(AssertionError,"duplicate"): validate(self.u,self.p,self.j)

    def test_selected_key_missing_rejected(self):
        self.write(self.p,[dict(CUT_OFF="2026-01-01",SYMBOL="ZZZ",FUT1_HIGH_PCT="1",FUT3_HIGH_PCT="1",FUT5_HIGH_PCT="1")])
        with self.assertRaisesRegex(AssertionError,"absent from universe"): validate(self.u,self.p,self.j)

    def test_selected_label_mismatch_rejected(self):
        bad=dict(self.prows[0]); bad["FUT5_HIGH_PCT"]="19.0"; self.write(self.p,[bad])
        with self.assertRaisesRegex(AssertionError,"label mismatch"): validate(self.u,self.p,self.j)

if __name__ == "__main__": unittest.main()
