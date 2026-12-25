import unittest
from pipeline.v11_3_replay_admission import validate_replay_admission
H="a"*64
class ReplayAdmissionIntegrationTests(unittest.TestCase):
 def setUp(self):
  self.admission={
   "schema_version":"1.0","use_authorization_status":"VERIFIED_WRITTEN_PERMISSION",
   "official_calendar_receipt":{"source_ref":"official-calendar-receipt-001","source_sha256":H},
   "date_window":{"start_date":"2026-01-01","end_date":"2026-01-02"},
   "official_sessions":["2026-01-01","2026-01-02"],
   "signals":[{"signal":{"cutoff_date":"2026-01-01","symbol":"ABC","series":"EQ","isin":"INE000A01000","signal_timestamp":"2026-01-01T15:30:00+05:30"},
    "pit_rows":[{"symbol":"ABC","series":"EQ","isin":"INE000A01000","effective_from":"2025-01-01","effective_to":None,"active":True,"eligible":True,"identity_source_status":"VERIFIED_PRIMARY","source_sha256":H}],
    "feature_lineage":[{"feature_name":"f1","max_source_timestamp":"2026-01-01T15:00:00+05:30","available_at":"2026-01-01T15:05:00+05:30","source_sha256":H,"source_ref":"official-file-001"}]}]}
  self.sessions=["2026-01-01","2026-01-02"]
  self.keys=[("2026-01-01","ABC")]
 def test_complete_admission_passes(self):
  r=validate_replay_admission(self.admission,self.sessions,self.keys)
  self.assertEqual(r["status"],"PASS"); self.assertEqual(r["signals"],1)
 def test_written_permission_missing_fails_closed(self):
  a=dict(self.admission,use_authorization_status="NOT_ESTABLISHED")
  with self.assertRaisesRegex(ValueError,"written permission"): validate_replay_admission(a,self.sessions,self.keys)
 def test_calendar_receipt_missing_fails_closed(self):
  a=dict(self.admission,official_calendar_receipt={})
  with self.assertRaisesRegex(ValueError,"calendar receipt"): validate_replay_admission(a,self.sessions,self.keys)
 def test_missing_market_session_fails_closed(self):
  with self.assertRaisesRegex(ValueError,"session spine mismatch"): validate_replay_admission(self.admission,["2026-01-01"],self.keys)
 def test_signal_key_missing_or_extra_fails_closed(self):
  with self.assertRaisesRegex(ValueError,"signal-key mismatch"): validate_replay_admission(self.admission,self.sessions,[])
 def test_pit_missing_fails_closed(self):
  a=dict(self.admission); a["signals"]=[dict(self.admission["signals"][0],pit_rows=[])]
  with self.assertRaisesRegex(ValueError,"exactly one"): validate_replay_admission(a,self.sessions,self.keys)
 def test_post_cutoff_lineage_fails_closed(self):
  a=dict(self.admission); rec=dict(self.admission["signals"][0]); rec["feature_lineage"]=[dict(rec["feature_lineage"][0],available_at="2026-01-01T15:31:00+05:30")]; a["signals"]=[rec]
  with self.assertRaisesRegex(ValueError,"look-ahead"): validate_replay_admission(a,self.sessions,self.keys)
if __name__=="__main__": unittest.main()
