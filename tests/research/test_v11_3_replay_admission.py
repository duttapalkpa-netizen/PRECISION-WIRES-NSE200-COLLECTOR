import unittest
from pipeline.v11_3_replay_admission import validate_session_spine, validate_pit_identity, validate_signal_lineage
H="a"*64
class SessionSpineTests(unittest.TestCase):
 def setUp(self): self.sessions=["2026-01-01","2026-01-02","2026-01-05"]
 def test_exact_spine_passes(self): self.assertEqual(validate_session_spine(self.sessions,self.sessions,"2026-01-01","2026-01-05")["sessions"],3)
 def test_missing_whole_market_session_fails(self):
  with self.assertRaisesRegex(ValueError,"missing=.*2026-01-02"): validate_session_spine(["2026-01-01","2026-01-05"],self.sessions,"2026-01-01","2026-01-05")
 def test_unofficial_date_fails(self):
  with self.assertRaisesRegex(ValueError,"unexpected=.*2026-01-03"): validate_session_spine(["2026-01-01","2026-01-03","2026-01-05"],self.sessions,"2026-01-01","2026-01-05")
 def test_duplicate_observed_fails(self):
  with self.assertRaisesRegex(ValueError,"duplicate observed"): validate_session_spine(self.sessions+[self.sessions[0]],self.sessions,"2026-01-01","2026-01-05")
 def test_duplicate_official_fails(self):
  with self.assertRaisesRegex(ValueError,"duplicate official"): validate_session_spine(self.sessions,self.sessions+[self.sessions[0]],"2026-01-01","2026-01-05")
class PITIdentityTests(unittest.TestCase):
 def setUp(self):
  self.signal={"cutoff_date":"2026-01-02","symbol":"ABC","series":"EQ","isin":"INE000A01000"}
  self.row={**self.signal,"effective_from":"2025-01-01","effective_to":None,"active":True,"eligible":True,"identity_source_status":"VERIFIED_PRIMARY","source_sha256":H}
 def test_unique_effective_pit_passes(self): self.assertEqual(validate_pit_identity(self.signal,[self.row])["status"],"PASS")
 def test_inactive_or_ineligible_fails(self):
  for field in ("active","eligible"):
   row=dict(self.row); row[field]=False
   with self.subTest(field=field),self.assertRaises(ValueError): validate_pit_identity(self.signal,[row])
 def test_missing_or_ambiguous_row_fails(self):
  with self.assertRaisesRegex(ValueError,"found 0"): validate_pit_identity(self.signal,[])
  with self.assertRaisesRegex(ValueError,"found 2"): validate_pit_identity(self.signal,[self.row,self.row])
 def test_wrong_identity_or_hash_fails(self):
  row=dict(self.row); row["isin"]="WRONG"
  with self.assertRaises(ValueError): validate_pit_identity(self.signal,[row])
  row=dict(self.row); row["source_sha256"]="bad"
  with self.assertRaisesRegex(ValueError,"SHA-256"): validate_pit_identity(self.signal,[row])
class SignalLineageTests(unittest.TestCase):
 def setUp(self):
  self.signal={"cutoff_date":"2026-01-02","signal_timestamp":"2026-01-02T15:30:00+05:30"}
  self.feature=[{"feature_name":"momentum_20d","max_source_timestamp":"2026-01-02T15:20:00+05:30","available_at":"2026-01-02T15:21:00+05:30","source_sha256":H,"source_ref":"official-file:abc"}]
 def test_cutoff_safe_lineage_passes(self): self.assertEqual(validate_signal_lineage(self.signal,self.feature)["status"],"PASS")
 def test_post_cutoff_source_fails(self):
  row=[dict(self.feature[0],max_source_timestamp="2026-01-02T15:31:00+05:30")]
  with self.assertRaisesRegex(ValueError,"look-ahead"): validate_signal_lineage(self.signal,row)
 def test_post_cutoff_availability_fails(self):
  row=[dict(self.feature[0],available_at="2026-01-02T15:31:00+05:30")]
  with self.assertRaisesRegex(ValueError,"look-ahead"): validate_signal_lineage(self.signal,row)
 def test_naive_timestamp_fails(self):
  signal=dict(self.signal,signal_timestamp="2026-01-02T15:30:00")
  with self.assertRaisesRegex(ValueError,"timezone"): validate_signal_lineage(signal,self.feature)
 def test_missing_hash_ref_or_duplicate_feature_fails(self):
  for patch in ({"source_sha256":"bad"},{"source_ref":""}):
   with self.assertRaises(ValueError): validate_signal_lineage(self.signal,[dict(self.feature[0],**patch)])
  with self.assertRaisesRegex(ValueError,"duplicate feature_name"): validate_signal_lineage(self.signal,self.feature*2)
if __name__=="__main__": unittest.main()
