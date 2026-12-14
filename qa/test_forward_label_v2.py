import unittest
from pipeline.forward_label_v2 import build_forward_labels


class ForwardLabelV2Tests(unittest.TestCase):
    sessions = [f"2026-01-0{i}" for i in range(1, 8)]

    def rows(self):
        return [
            {"security_id":"ISIN-X", "session_date":d, "close_price":100+i,
             "high_price":101+i, "source_valid":True, "identity_valid":True,
             "action_adjustment_valid":True}
            for i, d in enumerate(self.sessions)
        ]

    def test_horizons_use_exact_forward_sessions_and_exclude_cutoff(self):
        out=build_forward_labels(self.rows(), self.sessions, "2026-01-07")
        h1=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==1)
        h3=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==3)
        h5=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==5)
        self.assertEqual(h1["expected_sessions"], ["2026-01-02"])
        self.assertEqual(h3["expected_sessions"], ["2026-01-02","2026-01-03","2026-01-04"])
        self.assertEqual(h5["expected_sessions"], self.sessions[1:6])
        self.assertAlmostEqual(h3["high_return_pct"], (104/100-1)*100)
        self.assertAlmostEqual(h3["terminal_close_return_pct"], (103/100-1)*100)

    def test_missing_middle_session_does_not_compress_horizon(self):
        rows=[r for r in self.rows() if r["session_date"]!="2026-01-03"]
        out=build_forward_labels(rows,self.sessions,"2026-01-07")
        h3=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==3)
        self.assertEqual(h3["maturity_state"],"INCOMPLETE_SOURCE")
        self.assertEqual(h3["reason"],"MISSING_EXPECTED_SECURITY_SESSION")
        self.assertIsNone(h3["high_return_pct"])

    def test_partial_horizons_are_immature_not_negative(self):
        out=build_forward_labels(self.rows(),self.sessions,"2026-01-04")
        h5=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==5)
        self.assertEqual(h5["maturity_state"],"IMMATURE_FUTURE")
        self.assertIsNone(h5["high_return_pct"])

    def test_terminal_close_not_maximum_future_close(self):
        rows=self.rows()
        rows[1]["close_price"]=150
        rows[2]["close_price"]=125
        rows[3]["close_price"]=110
        out=build_forward_labels(rows,self.sessions,"2026-01-07")
        h3=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==3)
        self.assertAlmostEqual(h3["terminal_close_return_pct"],10.0)

    def test_duplicate_rows_quarantined(self):
        rows=self.rows(); rows.append(dict(rows[1]))
        out=build_forward_labels(rows,self.sessions,"2026-01-07")
        h1=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==1)
        self.assertEqual(h1["maturity_state"],"QUARANTINED_CONFLICT")

    def test_unvalidated_corporate_action_basis_quarantines_path(self):
        rows=self.rows(); rows[2]["action_adjustment_valid"]=False
        out=build_forward_labels(rows,self.sessions,"2026-01-07")
        h3=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==3)
        self.assertEqual(h3["maturity_state"],"ACTION_ADJUSTMENT_UNRESOLVED")

    def test_unvalidated_identity_is_not_joined(self):
        rows=self.rows(); rows[2]["identity_valid"]=False
        out=build_forward_labels(rows,self.sessions,"2026-01-07")
        h3=next(x for x in out if x["cutoff"]=="2026-01-01" and x["horizon"]==3)
        self.assertEqual(h3["maturity_state"],"IDENTITY_UNRESOLVED")

    def test_unknown_calendar_dates_rejected(self):
        rows=self.rows(); rows[0]["session_date"]="2026-01-08"
        with self.assertRaises(ValueError):
            build_forward_labels(rows,self.sessions,"2026-01-07")


if __name__=="__main__":
    unittest.main()
