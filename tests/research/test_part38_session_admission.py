import hashlib
import unittest
from research.part38_session_admission import evaluate_admission

RAW = b"immutable original session bytes"
BASE = {
 "sha256": hashlib.sha256(RAW).hexdigest(),
 "date1": "2026-02-01", "filename_date": "2026-02-01",
 "archive_member_integrity": True, "provenance_verified": True,
 "session_record": {
  "date":"2026-02-01","circular_ref":"NSE/CMTR/72349",
  "source_url":"https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf",
  "segment":"CAPITAL MARKET SEGMENT","session_type":"SPECIAL_LIVE_TRADING_SESSION",
  "evidence_status":"CIRCULAR_VERIFIED"},
 "session_identity_verified":True, "schema_ok":True,
 "duplicate_keys_clear":True, "ohlc_ok":True,
 "pit_membership_verified":True, "isin_continuity_verified":True,
 "permission_verified":True, "horizons_matured":True,
}

class Part38AdmissionTests(unittest.TestCase):
 def test_verified_sunday_special_session_can_pass(self):
  self.assertEqual(evaluate_admission(RAW, BASE)["status"], "ELIGIBLE")
 def test_missing_session_record_blocks(self):
  x={**BASE,"session_record":{}}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")
 def test_wrong_session_date_blocks(self):
  x={**BASE,"session_record":{**BASE["session_record"],"date":"2026-02-02"}}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")
 def test_wrong_segment_blocks(self):
  x={**BASE,"session_record":{**BASE["session_record"],"segment":"COMMODITY"}}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")
 def test_nonofficial_host_blocks(self):
  x={**BASE,"session_record":{**BASE["session_record"],"source_url":"https://example.com/circular.pdf"}}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")
 def test_explicit_closed_session_rejects(self):
  x={**BASE,"session_record":{**BASE["session_record"],"evidence_status":"SESSION_NOT_OPEN"}}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"REJECT_QUARANTINE")
 def test_hash_mismatch_rejects(self):
  x={**BASE,"sha256":"0"*64}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"REJECT_QUARANTINE")
 def test_missing_provenance_blocks(self):
  x={**BASE,"provenance_verified":None}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")
 def test_non_iso_date_format_rejects(self):
  x={**BASE,"date1":"20260201"}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"REJECT_QUARANTINE")
 def test_filename_date_mismatch_rejects(self):
  x={**BASE,"filename_date":"2026-02-02"}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"REJECT_QUARANTINE")
 def test_duplicate_keys_rejects(self):
  x={**BASE,"duplicate_keys_clear":False}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"REJECT_QUARANTINE")
 def test_missing_pit_blocks(self):
  x={**BASE,"pit_membership_verified":None}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")
 def test_permission_missing_blocks(self):
  x={**BASE,"permission_verified":None}
  self.assertEqual(evaluate_admission(RAW,x)["status"],"BLOCKED_UNKNOWN")

if __name__ == "__main__":
 unittest.main()
