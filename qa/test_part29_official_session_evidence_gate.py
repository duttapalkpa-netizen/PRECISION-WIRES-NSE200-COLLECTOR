import unittest
from qa.part29_official_session_evidence_gate import audit

BASE={"calendar_scope":"CAPITAL_MARKET_EQUITY","source_type":"OFFICIAL_NSE_CIRCULAR_REGISTER","special_sessions":[
 {"date":"2026-02-01","circular_ref":"NSE/CMTR/72349","circular_date":"2026-01-16","source_url":"https://nsearchives.nseindia.com/content/circulars/CMTR72349.pdf","segment":"CAPITAL MARKET SEGMENT","session_type":"SPECIAL_LIVE_TRADING_SESSION","evidence_status":"CIRCULAR_VERIFIED"},
 {"date":"2026-11-08","circular_ref":"NSE/CMTR/76941","circular_date":"2026-10-19","source_url":"https://archives.nseindia.com/content/circulars/CMTR76941.pdf","segment":"CAPITAL MARKET SEGMENT","session_type":"SPECIAL_LIVE_TRADING_SESSION","evidence_status":"CIRCULAR_VERIFIED"}],
 "security_eod_raw_files":{"2026-02-01":{"status":"PRESENT_HASH_VERIFIED"},"2026-11-08":{"status":"PRESENT_HASH_VERIFIED"}}}
class Part29OfficialSessionEvidenceTests(unittest.TestCase):
 def test_complete_official_calendar_and_raw_eod_pass(self): self.assertEqual(audit(BASE)["status"],"PASS")
 def test_index_calendar_scope_rejected(self):
  x={**BASE,"calendar_scope":"NIFTY50_INDEX_OBSERVATIONS"}; self.assertTrue(any("index observation calendars" in e for e in audit(x)["errors"]))
 def test_missing_circular_rejected(self):
  x={**BASE,"special_sessions":BASE["special_sessions"][:1]}; self.assertTrue(any("2026-11-08" in e for e in audit(x)["errors"]))
 def test_non_nse_url_rejected(self):
  x={**BASE,"special_sessions":[dict(r) for r in BASE["special_sessions"]]}; x["special_sessions"][0]["source_url"]="https://example.com/fake.pdf"; self.assertTrue(any("official NSE host" in e for e in audit(x)["errors"]))
 def test_raw_eod_missing_hash_rejected(self):
  x={**BASE,"security_eod_raw_files":{"2026-02-01":{"status":"NOT_PRESENT"}}}; self.assertTrue(any("raw bytes are not hash-verified" in e for e in audit(x)["errors"]))
 def test_wrong_segment_rejected(self):
  x={**BASE,"special_sessions":[dict(r) for r in BASE["special_sessions"]]}; x["special_sessions"][1]["segment"]="COMMODITY DERIVATIVES"; self.assertTrue(any("not for Capital Market Segment" in e for e in audit(x)["errors"]))
if __name__=="__main__": unittest.main()
