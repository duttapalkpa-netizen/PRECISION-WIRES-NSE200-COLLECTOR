import csv, hashlib, json, tempfile, unittest
from pathlib import Path
from research.extract_point_in_time_universe import extract

class ExtractorTests(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.d = Path(self.t.name)
        self.u, self.f = self.d/"u.csv", self.d/"f.csv"
        self.um, self.fm, self.c, self.o = self.d/"um.json", self.d/"fm.json", self.d/"c.json", self.d/"out"
        self.u.write_text("SYMBOL,ISIN\nAAA,INE000A01000\nBBB,INE000B01000\n")
        self.f.write_text("SYMBOL,VALUE\nAAA,12\n")
        sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        self.um.write_text(json.dumps({"cutoff_session":"2026-12-10","decision_asof_utc":"2026-12-10T10:00:00Z",
            "source_timestamp_utc":"2026-12-10T09:00:00Z","source_sha256":sha(self.u),
            "identity_validation_status":"PASS","universe_validation_status":"PASS"}))
        self.fm.write_text(json.dumps({"cutoff_session":"2026-12-10","source_timestamp_utc":"2026-12-10T09:30:00Z",
            "source_vintage":"test-fixture","source_id":"fixture","source_sha256":sha(self.f),
            "manifest_sha256":"b"*64,"provenance_validation_status":"PASS"}))
        self.c.write_text(json.dumps({"required_filters":[{"filter_id":"F1","column":"VALUE","operator":"gte","threshold":10}]}))
    def tearDown(self): self.t.cleanup()
    def run_extract(self): return extract(self.u,self.um,self.f,self.fm,self.c,self.o)
    def test_preserves_every_universe_member(self):
        r=self.run_extract(); self.assertEqual(r["status"],"PASS"); self.assertEqual(r["decision_rows"],2)
        with (self.o/"point_in_time_decisions.csv").open() as f: out=list(csv.DictReader(f))
        self.assertEqual([x["symbol"] for x in out],["AAA","BBB"])
        self.assertEqual(out[1]["selection_status"],"BLOCKED_UNKNOWN")
    def test_fails_on_lookahead(self):
        m=json.loads(self.fm.read_text()); m["source_timestamp_utc"]="2026-12-10T10:01:00Z"; self.fm.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError,"look-ahead"): self.run_extract()
    def test_fails_on_hash_mismatch(self):
        m=json.loads(self.um.read_text()); m["source_sha256"]="0"*64; self.um.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError,"SHA-256"): self.run_extract()
    def test_fails_on_duplicate_universe(self):
        self.u.write_text("SYMBOL,ISIN\nAAA,INE000A01000\nAAA,INE000A01000\n")
        m=json.loads(self.um.read_text()); m["source_sha256"]=hashlib.sha256(self.u.read_bytes()).hexdigest(); self.um.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError,"duplicate universe"): self.run_extract()

if __name__ == "__main__": unittest.main()
