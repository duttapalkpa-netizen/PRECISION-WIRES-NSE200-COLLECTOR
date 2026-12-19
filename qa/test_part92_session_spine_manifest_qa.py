import copy,unittest
from part92_session_spine_manifest_qa import validate
class ManifestQATests(unittest.TestCase):
 def setUp(self):
  self.good={"session_count":2,"date_count":2,"first_date":"2026-02-01","last_date":"2026-02-02","session_entries":[{"date":"2026-02-01","source_file":"sec_bhavdata_full_01022026.csv","source_archive":"a.zip","source_archive_sha256":"a"*64,"file_bytes":10,"file_sha256":"b"*64,"qa_status":"PASS","source_provenance":"retained"},{"date":"2026-02-02","source_file":"sec_bhavdata_full_02022026.csv","source_archive":"a.zip","source_archive_sha256":"a"*64,"file_bytes":11,"file_sha256":"c"*64,"qa_status":"PASS","source_provenance":"retained"}]}
 def test_valid_manifest(self):self.assertEqual(validate(self.good)[0],[])
 def test_duplicate_date_rejected(self):
  d=copy.deepcopy(self.good);d["session_entries"][1]["date"]="2026-02-01";self.assertIn("duplicate manifest dates",validate(d)[0])
 def test_filename_date_mismatch_rejected(self):
  d=copy.deepcopy(self.good);d["session_entries"][1]["source_file"]="sec_bhavdata_full_03022026.csv";self.assertTrue(any("filename date" in x for x in validate(d)[0]))
 def test_invalid_hash_rejected(self):
  d=copy.deepcopy(self.good);d["session_entries"][0]["file_sha256"]="bad";self.assertTrue(any("file_sha256" in x for x in validate(d)[0]))
 def test_count_mismatch_rejected(self):
  d=copy.deepcopy(self.good);d["session_count"]=3;self.assertIn("session_count != entry count",validate(d)[0])
 def test_nonchronological_rejected(self):
  d=copy.deepcopy(self.good);d["session_entries"].reverse();self.assertIn("manifest dates not chronological",validate(d)[0])
if __name__=="__main__":unittest.main()
