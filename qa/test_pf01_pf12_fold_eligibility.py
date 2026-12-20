import unittest
from datetime import date, timedelta
from contextlib import ExitStack
from unittest.mock import patch
import socket
import urllib.request

from pipeline.fold_label_eligibility_research import evaluate_fold_horizon


class PF01PF12ResearchOnlyTests(unittest.TestCase):
    cutoff = "2026-01-12"
    vintage = ["2026-01-08T12:00:00+00:00"]

    def sessions(self, n):
        sessions = ["2026-01-02", "2026-01-05", "2026-01-06", "2026-01-07", "2026-01-08"]
        return sessions[:n]

    def rows(self, sessions, returns=None):
        returns = returns or [1.0] * len(sessions)
        return [
            {"session_date": d, "high_return_pct": value,
             "available_at": "2026-01-08T15:00:00+00:00",
             "source_valid": True, "identity_valid": True,
             "action_adjustment_valid": True}
            for d, value in zip(sessions, returns)
        ]

    def evaluate(self, horizon, sessions, rows=None, **kwargs):
        return evaluate_fold_horizon(
            fold_cutoff=kwargs.get("fold_cutoff", self.cutoff),
            fold_cutoff_at=kwargs.get("cutoff_at", "2026-01-12T15:30:00+00:00"),
            horizon=horizon,
            expected_sessions=sessions,
            observations=self.rows(sessions) if rows is None else rows,
            feature_vintage_timestamps=kwargs.get("vintages", self.vintage),
            threshold_pct=kwargs.get("threshold", 2.0),
        )

    def test_pf01_zero_future_rows_remain_null_immature_not_zero(self):
        s = self.sessions(1)
        result = self.evaluate(1, s, rows=[])
        self.assertEqual(result["state"], "IMMATURE_FUTURE")
        self.assertIsNone(result["target"])

    def test_pf02_h3_one_future_session_remains_null(self):
        s = self.sessions(3)
        result = self.evaluate(3, s, rows=self.rows(s[:1]))
        self.assertEqual(result["state"], "INCOMPLETE_SOURCE")
        self.assertIsNone(result["target"])

    def test_pf03_h3_two_future_sessions_remain_null(self):
        s = self.sessions(3)
        result = self.evaluate(3, s, rows=self.rows(s[:2]))
        self.assertEqual(result["state"], "INCOMPLETE_SOURCE")
        self.assertIsNone(result["target"])

    def test_pf04_h5_one_to_four_future_sessions_remain_null(self):
        s = self.sessions(5)
        for count in range(1, 5):
            with self.subTest(observed=count):
                result = self.evaluate(5, s, rows=self.rows(s[:count]))
                self.assertEqual(result["state"], "INCOMPLETE_SOURCE")
                self.assertIsNone(result["target"])

    def test_pf05_exact_horizon_matures(self):
        s = self.sessions(1)
        result = self.evaluate(1, s, rows=self.rows(s, [1.0]))
        self.assertEqual(result["state"], "MATURED_VALID")
        self.assertEqual(result["target"], 0)

    def test_pf06_missing_middle_session_is_not_compressed(self):
        s = self.sessions(3)
        rows = self.rows([s[0], s[2]])
        result = self.evaluate(3, s, rows=rows)
        self.assertEqual(result["state"], "INCOMPLETE_SOURCE")
        self.assertIsNone(result["target"])

    def test_pf07_matured_below_threshold_is_valid_zero(self):
        s = self.sessions(1)
        result = self.evaluate(1, s, rows=self.rows(s, [1.99]))
        self.assertEqual((result["state"], result["target"]), ("MATURED_VALID", 0))

    def test_pf08_matured_at_or_above_threshold_is_valid_one(self):
        s = self.sessions(1)
        result = self.evaluate(1, s, rows=self.rows(s, [2.0]))
        self.assertEqual((result["state"], result["target"]), ("MATURED_VALID", 1))

    def test_pf09_horizons_have_independent_maturity_masks(self):
        s1, s3, s5 = self.sessions(1), self.sessions(3), self.sessions(5)
        results = [
            self.evaluate(1, s1, rows=self.rows(s1)),
            self.evaluate(3, s3, rows=self.rows(s3[:2])),
            self.evaluate(5, s5, rows=self.rows(s5[:4])),
        ]
        self.assertEqual([x["state"] for x in results],
                         ["MATURED_VALID", "INCOMPLETE_SOURCE", "INCOMPLETE_SOURCE"])
        self.assertEqual([x["target"] for x in results], [0, None, None])

    def test_pf10_label_end_equal_to_fold_cutoff_is_excluded(self):
        s = ["2026-01-08", "2026-01-09", "2026-01-12"]
        result = self.evaluate(3, s, rows=self.rows(s))
        self.assertEqual(result["state"], "POST_CUTOFF")
        self.assertIsNone(result["target"])

    def test_pf11_post_cutoff_or_unknown_publication_is_not_eligible(self):
        s = self.sessions(1)
        late = self.rows(s)
        late[0]["available_at"] = "2026-01-13T00:01:00+00:00"
        result = self.evaluate(1, s, rows=late)
        self.assertEqual(result["state"], "POST_CUTOFF")
        self.assertIsNone(result["target"])
        same_day_late = self.rows(s)
        same_day_late[0]["available_at"] = "2026-01-12T15:30:01+00:00"
        result = self.evaluate(1, s, rows=same_day_late)
        self.assertEqual(result["state"], "POST_CUTOFF")
        self.assertIsNone(result["target"])
        unknown = self.rows(s)
        unknown[0]["available_at"] = None
        result = self.evaluate(1, s, rows=unknown)
        self.assertEqual(result["state"], "AVAILABILITY_UNKNOWN")
        self.assertIsNone(result["target"])

    def test_pf12_post_cutoff_future_mutation_cannot_change_fold_label(self):
        s = self.sessions(1)
        base = self.rows(s, [2.5])
        before = self.evaluate(1, s, rows=base)
        mutated = base + [
            {
                "session_date": "2026-01-13", "high_return_pct": 9999.0,
                "available_at": "2026-01-13T00:00:00+00:00",
                "source_valid": True, "identity_valid": True,
                "action_adjustment_valid": True,
            },
            {
                "session_date": s[0], "high_return_pct": 9999.0,
                "available_at": "2026-01-13T00:00:00+00:00",
                "source_valid": True, "identity_valid": True,
                "action_adjustment_valid": True,
            },
        ]
        after = self.evaluate(1, s, rows=mutated)
        self.assertEqual(before, after)

    def test_feature_vintage_after_cutoff_is_excluded(self):
        s = self.sessions(1)
        result = self.evaluate(1, s, vintages=["2026-01-12T15:30:01+00:00"])
        self.assertEqual(result["state"], "POST_CUTOFF")
        self.assertIsNone(result["target"])


class PFNetworkIsolationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stack = ExitStack()
        denied = lambda *args, **kwargs: (_ for _ in ()).throw(AssertionError("network access denied in PF test"))
        cls.stack.enter_context(patch("socket.create_connection", side_effect=denied))
        cls.stack.enter_context(patch("socket.socket.connect", side_effect=denied))
        cls.stack.enter_context(patch("urllib.request.urlopen", side_effect=denied))
        try:
            import requests.sessions
            cls.stack.enter_context(patch("requests.sessions.Session.request", side_effect=denied))
        except ImportError:
            pass

    @classmethod
    def tearDownClass(cls):
        cls.stack.close()

    def test_network_denial_sentinels_are_active(self):
        with self.assertRaisesRegex(AssertionError, "network access denied"):
            socket.create_connection(("example.invalid", 443))
        with self.assertRaisesRegex(AssertionError, "network access denied"):
            urllib.request.urlopen("https://example.invalid")


if __name__ == "__main__":
    unittest.main()
