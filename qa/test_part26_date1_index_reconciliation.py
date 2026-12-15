import tempfile
import unittest
from pathlib import Path
import pandas as pd
from qa.part26_date1_index_reconciliation import audit

class Part26ReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.d = Path(self.tmp.name)
        pd.DataFrame([
            {"SYMBOL":"AAA","SERIES":"EQ","DATE1":"2026-01-21"},
            {"SYMBOL":"BBB","SERIES":"EQ","DATE1":"2026-01-22"},
            {"SYMBOL":"CCC","SERIES":"EQ","DATE1":"2026-01-23"},
        ]).to_csv(self.d/"security.csv", index=False)
        pd.DataFrame([
            {"Index Name":"NIFTY 50","Date":"21 Jan 2026","Open":1,"High":1,"Low":1,"Close":1},
            {"Index Name":"NIFTY 50","Date":"22 Jan 2026","Open":1,"High":1,"Low":1,"Close":1},
            {"Index Name":"NIFTY 50","Date":"23 Jan 2026","Open":1,"High":1,"Low":1,"Close":1},
        ]).to_csv(self.d/"index.csv", index=False)
        pd.DataFrame([
            {"date":"2026-01-21","expected_index_observation":True},
            {"date":"2026-01-22","expected_index_observation":True},
            {"date":"2026-01-23","expected_index_observation":True},
            {"date":"2026-01-24","expected_index_observation":False},
        ]).to_csv(self.d/"calendar.csv", index=False)
    def tearDown(self):
        self.tmp.cleanup()
    def paths(self):
        return [str(self.d/x) for x in ("security.csv","index.csv","calendar.csv")]
    def test_exact_index_and_security_dates_pass(self):
        r=audit(*self.paths())
        self.assertTrue(r["index_expected_date_reconciliation_pass"])
        self.assertEqual(r["security_missing_expected_dates_within_file_window"],[])
    def test_missing_index_session_fails_index_gate(self):
        p=self.d/"index.csv"
        pd.read_csv(p).iloc[:1].to_csv(p,index=False)
        r=audit(*self.paths())
        self.assertFalse(r["index_expected_date_reconciliation_pass"])
        self.assertEqual(r["index_missing_expected_dates"],["2026-01-22","2026-01-23"])
    def test_missing_security_date_is_partial_not_index_fail(self):
        p=self.d/"security.csv"
        pd.read_csv(p).iloc[[0,2]].to_csv(p,index=False)
        r=audit(*self.paths())
        self.assertTrue(r["index_expected_date_reconciliation_pass"])
        self.assertEqual(r["security_missing_expected_dates_within_file_window"],["2026-01-22"])
        self.assertTrue(r["security_date_coverage_partial"])
    def test_duplicate_security_key_rejected(self):
        p=self.d/"security.csv"
        df=pd.read_csv(p)
        pd.concat([df,df.iloc[[0]]]).to_csv(p,index=False)
        with self.assertRaisesRegex(ValueError,"duplicate SYMBOL/SERIES/DATE1"):
            audit(*self.paths())
    def test_duplicate_index_date_rejected(self):
        p=self.d/"index.csv"
        df=pd.read_csv(p)
        pd.concat([df,df.iloc[[0]]]).to_csv(p,index=False)
        with self.assertRaisesRegex(ValueError,"duplicate index dates"):
            audit(*self.paths())
    def test_duplicate_calendar_date_rejected(self):
        p=self.d/"calendar.csv"
        df=pd.read_csv(p)
        pd.concat([df,df.iloc[[0]]]).to_csv(p,index=False)
        with self.assertRaisesRegex(ValueError,"duplicate calendar dates"):
            audit(*self.paths())

if __name__=="__main__":
    unittest.main()
