"""Regression tests for explicit exchange-spine forward labels."""
import unittest
import pandas as pd

from research.part109_3_exact_session_forward_labels import build_exact_forward_labels


SPINE = [f"2026-01-0{i}" for i in range(1, 7)]


class ExplicitSessionSpineTests(unittest.TestCase):
    def panel(self):
        rows = [
            {"SYMBOL":"A","SERIES":"EQ","DATE":f"2026-01-0{i}","HIGH_PRICE":v,"CLOSE_PRICE":100}
            for i,v in enumerate([999,101,103,102,106,105], start=1)
        ]
        rows += [
            {"SYMBOL":"B","SERIES":"EQ","DATE":f"2026-01-0{i}","HIGH_PRICE":50+i,"CLOSE_PRICE":50}
            for i in range(1,7)
        ]
        return pd.DataFrame(rows)

    def cutoff(self, symbol="A", date="2026-01-01", series="EQ"):
        return pd.DataFrame([{"CUT_OFF":date,"SYMBOL":symbol,"SERIES":series}])

    def test_exact_forward_max_excludes_cutoff_and_uses_future_only(self):
        out=build_exact_forward_labels(self.panel(),self.cutoff(),SPINE,(1,3,5))
        self.assertEqual(out.MATURITY_STATUS.tolist(),["MATURED_VALID"]*3)
        self.assertEqual(out.FUTURE_MAX_HIGH.tolist(),["101","103","106"])
        self.assertEqual(out.FUTURE_HIGH_PCT.tolist(),["1.00","3.00","6.00"])

    def test_whole_exchange_date_missing_from_all_symbols_is_not_compressed(self):
        p=self.panel()
        p=p[p.DATE!="2026-01-03"]
        out=build_exact_forward_labels(p,self.cutoff(),SPINE,(1,3,5))
        h3=out[out.HORIZON_SESSIONS==3].iloc[0]
        self.assertEqual(h3.MATURITY_STATUS,"UNKNOWN_CENSORED")
        self.assertEqual(h3.OBSERVED_SECURITY_ROWS,2)
        self.assertEqual(h3.NON_NULL_FUTURE_HIGH_COUNT,2)
        self.assertIsNone(h3.FUTURE_HIGH_PCT)

    def test_missing_security_row_is_censored_not_compressed(self):
        p=self.panel()
        p=p[~((p.SYMBOL=="A") & (p.DATE=="2026-01-03"))]
        out=build_exact_forward_labels(p,self.cutoff(),SPINE,(1,3,5))
        h3=out[out.HORIZON_SESSIONS==3].iloc[0]
        self.assertEqual(h3.MATURITY_STATUS,"UNKNOWN_CENSORED")
        self.assertEqual(h3.OBSERVED_SECURITY_ROWS,2)

    def test_cutoff_and_future_only_no_lookahead(self):
        p=self.panel()
        base=build_exact_forward_labels(p,self.cutoff(),SPINE,(1,3,5))
        p.loc[p.DATE=="2026-01-01","HIGH_PRICE"]=50000
        changed=build_exact_forward_labels(p,self.cutoff(),SPINE,(1,3,5))
        self.assertEqual(base.FUTURE_HIGH_PCT.tolist(),changed.FUTURE_HIGH_PCT.tolist())

    def test_insufficient_tail_is_censored(self):
        out=build_exact_forward_labels(self.panel(),self.cutoff(date="2026-01-05"),SPINE,(1,3,5))
        h3=out[out.HORIZON_SESSIONS==3].iloc[0]
        self.assertEqual(h3.MATURITY_STATUS,"UNKNOWN_CENSORED")
        self.assertEqual(h3.OBSERVED_SECURITY_ROWS,1)

    def test_duplicate_panel_identity_date_fails_closed(self):
        p=pd.concat([self.panel(),self.panel().iloc[[0]]],ignore_index=True)
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(p,self.cutoff(),SPINE,(1,))

    def test_duplicate_cutoff_key_fails_closed(self):
        c=pd.concat([self.cutoff(),self.cutoff()],ignore_index=True)
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(self.panel(),c,SPINE,(1,))

    def test_series_identity_isolated(self):
        p=self.panel()
        extra=p.copy(); extra["SERIES"]="BE"; extra["HIGH_PRICE"]=500
        out=build_exact_forward_labels(pd.concat([p,extra],ignore_index=True),self.cutoff(series="EQ"),SPINE,(1,))
        self.assertEqual(out.iloc[0].FUTURE_MAX_HIGH,"101")

    def test_multi_series_requires_explicit_series(self):
        p=self.panel()
        extra=p.copy(); extra["SERIES"]="BE"
        c=pd.DataFrame([{"CUT_OFF":"2026-01-01","SYMBOL":"A"}])
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(pd.concat([p,extra],ignore_index=True),c,SPINE,(1,))

    def test_cutoff_missing_from_panel_fails_closed(self):
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(self.panel(),self.cutoff(date="2026-01-07"),SPINE,(1,))

    def test_panel_date_outside_spine_fails_closed(self):
        p=self.panel()
        p.loc[p.index[0],"DATE"]="2026-01-07"
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(p,self.cutoff(),SPINE,(1,))

    def test_calendar_must_be_ascending_and_unique(self):
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(self.panel(),self.cutoff(),list(reversed(SPINE)),(1,))
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(self.panel(),self.cutoff(),SPINE+[SPINE[-1]],(1,))

    def test_nonpositive_future_high_fails_closed(self):
        p=self.panel()
        p.loc[(p.SYMBOL=="A") & (p.DATE=="2026-01-02"),"HIGH_PRICE"]=0
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(p,self.cutoff(),SPINE,(1,))

    def test_nonpositive_cutoff_close_fails_closed(self):
        p=self.panel()
        p.loc[(p.SYMBOL=="A") & (p.DATE=="2026-01-01"),"CLOSE_PRICE"]=0
        with self.assertRaises(AssertionError):
            build_exact_forward_labels(p,self.cutoff(),SPINE,(1,))


if __name__ == "__main__":
    unittest.main()
