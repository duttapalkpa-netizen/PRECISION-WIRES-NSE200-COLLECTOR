"""Regression tests for exact exchange-session maturity and no-lookahead."""
import unittest
import pandas as pd

from research.part83_exact_session_forward_labels import build_exact_forward_labels


class ExactSessionForwardLabelTests(unittest.TestCase):
    def panel(self):
        rows = [
            {"SYMBOL":"A","SERIES":"EQ","DATE":f"2026-01-0{i}","HIGH_PRICE":v,"CLOSE_PRICE":100}
            for i,v in enumerate([999,101,103,102,106,105], start=1)
        ]
        # B supplies the exchange-wide session spine even when A misses a date.
        rows += [
            {"SYMBOL":"B","SERIES":"EQ","DATE":f"2026-01-0{i}","HIGH_PRICE":50+i,"CLOSE_PRICE":50}
            for i in range(1,7)
        ]
        return pd.DataFrame(rows)

    def cutoff(self, symbol="A", date="2026-01-01", series="EQ"):
        return pd.DataFrame([{"CUT_OFF":date,"SYMBOL":symbol,"SERIES":series}])

    def test_exact_forward_max_excludes_cutoff_and_uses_future_only(self):
        out=build_exact_forward_labels(self.panel(),self.cutoff(),(1,3,5))
        self.assertEqual(out.MATURITY_STATUS.tolist(),["MATURED_VALID"]*3)
        self.assertEqual(out.FUTURE_MAX_HIGH.tolist(),["101","103","106"])
        self.assertEqual(out.FUTURE_HIGH_PCT.tolist(),["1.00","3.00","6.00"])

    def test_no_lookahead_prior_and_cutoff_high_do_not_change_labels(self):
        p=self.panel(); base=build_exact_forward_labels(p,self.cutoff(),(1,3,5))
        p.loc[p.DATE=="2026-01-01","HIGH_PRICE"]=50000
        changed=build_exact_forward_labels(p,self.cutoff(),(1,3,5))
        self.assertEqual(base.FUTURE_HIGH_PCT.tolist(),changed.FUTURE_HIGH_PCT.tolist())

    def test_missing_middle_session_is_censored_not_compressed(self):
        p=self.panel(); p=p[~((p.SYMBOL=="A") & (p.DATE=="2026-01-03"))]
        out=build_exact_forward_labels(p,self.cutoff(),(1,3,5))
        h3=out[out.HORIZON_SESSIONS==3].iloc[0]
        self.assertEqual(h3.MATURITY_STATUS,"UNKNOWN_CENSORED")
        self.assertEqual(h3.OBSERVED_FUTURE_SESSIONS,2)
        self.assertIsNone(h3.FUTURE_HIGH_PCT)

    def test_insufficient_tail_is_censored(self):
        out=build_exact_forward_labels(self.panel(),self.cutoff(date="2026-01-05"),(1,3,5))
        h3=out[out.HORIZON_SESSIONS==3].iloc[0]
        self.assertEqual(h3.MATURITY_STATUS,"UNKNOWN_CENSORED")
        self.assertEqual(h3.OBSERVED_FUTURE_SESSIONS,1)

    def test_duplicate_panel_identity_date_fails_closed(self):
        p=pd.concat([self.panel(),self.panel().iloc[[0]]],ignore_index=True)
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(p,self.cutoff(),(1,))

    def test_duplicate_cutoff_key_fails_closed(self):
        c=pd.concat([self.cutoff(),self.cutoff()],ignore_index=True)
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(self.panel(),c,(1,))

    def test_series_identity_isolated(self):
        p=self.panel(); extra=p.copy(); extra["SERIES"]="BE"; extra["HIGH_PRICE"]=500
        out=build_exact_forward_labels(pd.concat([p,extra],ignore_index=True),self.cutoff(series="EQ"),(1,))
        self.assertEqual(out.iloc[0].FUTURE_MAX_HIGH,"101")

    def test_multi_series_requires_explicit_series(self):
        p=self.panel(); extra=p.copy(); extra["SERIES"]="BE"
        c=pd.DataFrame([{"CUT_OFF":"2026-01-01","SYMBOL":"A"}])
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(pd.concat([p,extra],ignore_index=True),c,(1,))

    def test_cutoff_missing_from_panel_fails_closed(self):
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(self.panel(),self.cutoff(date="2026-01-07"),(1,))


if __name__=="__main__":
    unittest.main()
