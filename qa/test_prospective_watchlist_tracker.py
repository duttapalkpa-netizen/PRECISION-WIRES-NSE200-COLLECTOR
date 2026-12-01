import hashlib
import json
import tempfile
import unittest
from pathlib import Path
import pandas as pd
from prospective_watchlist_tracker import run_tracker, load_session_spine, outcome

class CalendarAwareTrackerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.sessions = self.root / "sessions.csv"
        self.manifest = self.root / "sessions.json"
        self.picks = self.root / "picks.csv"
        self.prices = self.root / "prices.csv"
        self.ledger = self.root / "ledger.csv"
        self.dates = pd.to_datetime([
            "2026-11-23", "2026-11-25", "2026-11-26", "2026-11-27",
            "2026-11-30", "2026-12-01"
        ])
        pd.DataFrame({"DATE": self.dates.strftime("%Y-%m-%d")}).to_csv(self.sessions, index=False)
        self.write_manifest()
        pd.DataFrame([{
            "CUT_OFF":"2026-11-23", "SYMBOL":"ABC", "SELECTOR":"CURRENT_WINNER_PROB",
            "WATCH_RANK":1, "BASE_RANK":2, "SELECTION_SCORE_VALUE":99.0
        }]).to_csv(self.picks, index=False)
        rows = [{"SYMBOL":"ABC","DATE":d.strftime("%Y-%m-%d"),"CLOSE_PRICE":100,"HIGH_PRICE":h}
                for d,h in zip(self.dates,[100,106,108,112,115,122])]
        pd.DataFrame(rows).to_csv(self.prices,index=False)

    def tearDown(self):
        self.tmp.cleanup()

    def write_manifest(self):
        self.manifest.write_text(json.dumps({
            "calendar_type":"official_nse", "version":"fixture-2026-v1",
            "source":"NSE official calendar fixture", "source_url":"https://www.nseindia.com/",
            "retrieved_at":"2026-12-01T00:00:00Z",
            "sha256":hashlib.sha256(self.sessions.read_bytes()).hexdigest()
        }))

    def test_calendar_excludes_holiday_and_records_each_horizon_end(self):
        sessions=load_session_spine(self.sessions,self.manifest)
        prices=pd.read_csv(self.prices)
        result=outcome(prices,"2026-11-23","ABC",sessions)
        self.assertEqual(result["T1_OUTCOME_LAST_DATE"],"2026-11-25")
        self.assertEqual(result["T3_OUTCOME_LAST_DATE"],"2026-11-27")
        self.assertEqual(result["T5_OUTCOME_LAST_DATE"],"2026-12-01")
        self.assertTrue(result["MATURED_T1"])
        self.assertTrue(result["MATURED_T3"])
        self.assertTrue(result["MATURED_T5"])

    def test_tracker_persists_horizon_specific_dates(self):
        result=run_tracker(self.picks,self.prices,self.ledger,self.sessions,self.manifest)
        row=result.iloc[0]
        self.assertEqual(row["T1_OUTCOME_LAST_DATE"],"2026-11-25")
        self.assertEqual(row["T3_OUTCOME_LAST_DATE"],"2026-11-27")
        self.assertEqual(row["T5_OUTCOME_LAST_DATE"],"2026-12-01")

    def test_missing_calendar_blocks(self):
        with self.assertRaises(SystemExit):
            load_session_spine(self.root/"missing.csv",self.manifest)

    def test_tampered_calendar_hash_blocks(self):
        self.sessions.write_text("DATE\n2026-11-23\n")
        with self.assertRaises(SystemExit):
            load_session_spine(self.sessions,self.manifest)

    def test_unofficial_calendar_source_blocks(self):
        manifest=json.loads(self.manifest.read_text())
        manifest["source_url"]="https://example.com/calendar"
        self.manifest.write_text(json.dumps(manifest))
        with self.assertRaises(SystemExit):
            load_session_spine(self.sessions,self.manifest)

    def test_duplicate_price_date_rejected(self):
        prices=pd.read_csv(self.prices)
        prices=pd.concat([prices,prices.iloc[[1]]],ignore_index=True)
        with self.assertRaises(ValueError):
            outcome(prices,"2026-11-23","ABC",load_session_spine(self.sessions,self.manifest))

    def test_holiday_or_non_session_price_row_rejected(self):
        prices=pd.read_csv(self.prices)
        holiday=pd.DataFrame([{"SYMBOL":"ABC","DATE":"2026-11-24","CLOSE_PRICE":100,"HIGH_PRICE":110}])
        prices=pd.concat([prices,holiday],ignore_index=True).sort_values("DATE")
        with self.assertRaises(ValueError):
            outcome(prices,"2026-11-23","ABC",load_session_spine(self.sessions,self.manifest))

    def test_out_of_order_price_rows_rejected(self):
        prices=pd.read_csv(self.prices).iloc[[0,2,1,3,4,5]]
        with self.assertRaises(ValueError):
            outcome(prices,"2026-11-23","ABC",load_session_spine(self.sessions,self.manifest))

    def test_missing_expected_session_keeps_horizon_pending(self):
        prices=pd.read_csv(self.prices)
        prices=prices[prices.DATE!="2026-11-25"]
        result=outcome(prices,"2026-11-23","ABC",load_session_spine(self.sessions,self.manifest))
        self.assertFalse(result["MATURED_T1"])
        self.assertFalse(result["MATURED_T3"])
        self.assertFalse(result["MATURED_T5"])

    def test_cutoff_must_be_in_session_spine(self):
        with self.assertRaises(ValueError):
            outcome(pd.read_csv(self.prices),"2026-11-24","ABC",
                    load_session_spine(self.sessions,self.manifest))

if __name__ == "__main__":
    unittest.main()
