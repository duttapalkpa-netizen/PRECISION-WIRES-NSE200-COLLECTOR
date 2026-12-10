import unittest
import pandas as pd
from collector.raw_session_dates import resolve_embedded_session_date

class RawSessionDateTests(unittest.TestCase):
    def test_uses_embedded_date_when_filename_is_stale(self):
        frame=pd.DataFrame({" DATE1":["02-Mar-2026","02-Mar-2026"]})
        embedded, filename, mismatch=resolve_embedded_session_date(frame,"sec_bhavdata_full_03032026.csv")
        self.assertEqual(embedded.strftime("%Y-%m-%d"),"2026-03-02")
        self.assertEqual(filename.strftime("%Y-%m-%d"),"2026-03-03")
        self.assertTrue(mismatch)

    def test_accepts_matching_filename_and_embedded_date(self):
        frame=pd.DataFrame({"DATE1":["16-Feb-2026","16-Feb-2026"]})
        embedded, filename, mismatch=resolve_embedded_session_date(frame,"sec_bhavdata_full_16022026.csv")
        self.assertEqual(embedded,filename)
        self.assertFalse(mismatch)

    def test_rejects_mixed_embedded_dates(self):
        frame=pd.DataFrame({"DATE1":["02-Mar-2026","03-Mar-2026"]})
        with self.assertRaisesRegex(ValueError,"more than one session"):
            resolve_embedded_session_date(frame,"sec_bhavdata_full_03032026.csv")

    def test_rejects_missing_embedded_date(self):
        frame=pd.DataFrame({"SYMBOL":["AAA"]})
        with self.assertRaisesRegex(ValueError,"DATE1 column is missing"):
            resolve_embedded_session_date(frame,"sec_bhavdata_full_03032026.csv")

if __name__=="__main__": unittest.main()
