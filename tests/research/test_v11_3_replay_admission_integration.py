import unittest
from pipeline.v11_3_replay_admission import validate_replay_admission
H="a"*64
class ReplayAdmissionIntegrationTests(unittest.TestCase):
 def setUp(self):
  self.admission={
   "schema_version":"1.0","use_authorization_status":"VERIFIED_WRITTEN_PERMISSION",
   "permission_evidence":{"verification_status":"VERIFIED_PRIMARY_DOCUMENT","scope":"SPECULATIVE_RESEARCH_SIMULATION","issuer":"NSE","document_ref":"permission-document-001","document_sha256":H,"valid_from":"2025-12-01","valid_to":"2026-12-31"},
   "official_calendar_receipt":{"verification_status":"VERIFIED_PRIMARY_BYTES","source_ref":"official-calendar-receipt-001","source_url":"https://example.invalid/calendar.csv","byte_count":128,"source_sha256":H},
   "date_window":{"start_date":"2026-01-01","end_date":"2026-01-02"},
   "official_sessions":["2026-01-01","2026-01-02"],
   "signals":[{"signal":{"cutoff_date":"2026-01-01","symbol":"ABC","series":"EQ","isin":"INE000A01000","signal_timestamp":"2026-01-01T15:30:00+05:30"},
    "pit_rows":[{"symbol":"ABC","series":"EQ","isin":"INE000A01000","effective_from":"2025-01-01","effective_to":None,"active":True,"eligible":True,"identity_source_status":"VERIFIED_PRIMARY","source_sha256":H}],
    "feature_lineage":[{"feature_name":"f1","max_source_timestamp":"2026-01-01T15:00:00+05:30","available_at":"2026-01-01T15:05:00+05:30","source_sha256":H,"source_ref":"official-file-001"}]}]}
  self.sessions=["2026-01-01","2026-01-02"]
  self.keys=[("2026-01-01","ABC","EQ","INE000A01000")]
 def test_complete_admission_passes(self):
  r=validate_replay_admission(self.admission,self.sessions,self.keys)
  self.assertEqual(r["status"],"PASS"); self.assertEqual(r["signals"],1)
 def test_written_permission_missing_fails_closed(self):
  a=dict(self.admission,use_authorization_status="NOT_ESTABLISHED")
  with self.assertRaisesRegex(ValueError,"written permission"): validate_replay_admission(a,self.sessions,self.keys)
 def test_calendar_receipt_missing_fails_closed(self):
  a=dict(self.admission,official_calendar_receipt={})
  with self.assertRaisesRegex(ValueError,"calendar must have independently verified"): validate_replay_admission(a,self.sessions,self.keys)
 def test_permission_status_string_without_document_fails_closed(self):
  a=dict(self.admission); a.pop("permission_evidence")
  with self.assertRaisesRegex(ValueError,"permission_evidence is required"): validate_replay_admission(a,self.sessions,self.keys)
 def test_permission_scope_mismatch_fails_closed(self):
  a=dict(self.admission); a["permission_evidence"]=dict(a["permission_evidence"],scope="ACADEMIC_RESEARCH")
  with self.assertRaisesRegex(ValueError,"scope does not explicitly cover"): validate_replay_admission(a,self.sessions,self.keys)
 def test_permission_expiry_before_replay_window_fails_closed(self):
  a=dict(self.admission); a["permission_evidence"]=dict(a["permission_evidence"],valid_to="2025-12-31")
  with self.assertRaisesRegex(ValueError,"validity does not cover"): validate_replay_admission(a,self.sessions,self.keys)
 def test_calendar_receipt_without_bytes_fails_closed(self):
  a=dict(self.admission); a["official_calendar_receipt"]=dict(a["official_calendar_receipt"],byte_count=0)
  with self.assertRaisesRegex(ValueError,"positive byte_count"): validate_replay_admission(a,self.sessions,self.keys)
 def test_signal_cutoff_not_official_session_fails_closed(self):
  a=dict(self.admission); a["date_window"]=dict(a["date_window"],end_date="2026-01-03"); a["signals"]=[dict(a["signals"][0],signal=dict(a["signals"][0]["signal"],cutoff_date="2026-01-03"))]
  with self.assertRaisesRegex(ValueError,"signal cutoff is not an official session"): validate_replay_admission(a,self.sessions,[("2026-01-03","ABC","EQ","INE000A01000")])
 def test_missing_market_session_fails_closed(self):
  with self.assertRaisesRegex(ValueError,"session spine mismatch"): validate_replay_admission(self.admission,["2026-01-01"],self.keys)
 def test_signal_key_missing_or_extra_fails_closed(self):
  with self.assertRaisesRegex(ValueError,"signal-key mismatch"): validate_replay_admission(self.admission,self.sessions,[])
 def test_series_or_isin_mismatch_fails_closed(self):
  with self.assertRaisesRegex(ValueError,"signal-key mismatch"):
   validate_replay_admission(self.admission,self.sessions,[("2026-01-01","ABC","P1","INE000A01000")])
 def test_missing_series_or_isin_fails_closed(self):
  a=dict(self.admission); a["signals"]=[dict(self.admission["signals"][0],signal=dict(a["signals"][0]["signal"]))]
  a["signals"][0]["signal"].pop("isin")
  with self.assertRaisesRegex(ValueError,"non-empty symbol, series and isin"):
   validate_replay_admission(a,self.sessions,self.keys)
 def test_duplicate_full_identity_fails_closed(self):
  a=dict(self.admission); a["signals"]=self.admission["signals"]*2
  with self.assertRaisesRegex(ValueError,"duplicate admission signal"):
   validate_replay_admission(a,self.sessions,self.keys)
 def test_pit_missing_fails_closed(self):
  a=dict(self.admission); a["signals"]=[dict(self.admission["signals"][0],pit_rows=[])]
  with self.assertRaisesRegex(ValueError,"exactly one"): validate_replay_admission(a,self.sessions,self.keys)
 def test_post_cutoff_lineage_fails_closed(self):
  a=dict(self.admission); rec=dict(self.admission["signals"][0]); rec["feature_lineage"]=[dict(rec["feature_lineage"][0],available_at="2026-01-01T15:31:00+05:30")]; a["signals"]=[rec]
  with self.assertRaisesRegex(ValueError,"look-ahead"): validate_replay_admission(a,self.sessions,self.keys)
if __name__=="__main__": unittest.main()
