"""Part-48 offline schema-contract regressions; tiny synthetic fixtures only.

Run from repository root:
  python -m unittest qa.test_part48_schema_contracts -v

No network, NSE data, Actions dispatch, or production writes are used.
"""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from prospective_watchlist_tracker import (
    load_session_spine, outcome, run_tracker,
)

ROOT = Path(__file__).resolve().parents[1]
TRACKER_SOURCE = ROOT / "prospective_watchlist_tracker.py"
HIDDEN_SOURCE = ROOT / "pipeline" / "hidden_winner_watchlist.py"
EXPERIMENT_SOURCE = ROOT / "pipeline" / "watchlist_selector_experiment.py"


class Part48SchemaContractTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.sessions = self.root / "sessions.csv"
        self.manifest = self.root / "manifest.json"
        self.picks = self.root / "picks.csv"
        self.prices = self.root / "prices.csv"
        self.ledger = self.root / "ledger.csv"
        self.dates = pd.to_datetime([
            "2026-11-23", "2026-11-25", "2026-11-26",
            "2026-11-27", "2026-11-30", "2026-12-01",
        ])
        pd.DataFrame({"DATE": self.dates.strftime("%Y-%m-%d")}).to_csv(
            self.sessions, index=False
        )
        self.write_manifest()
        pd.DataFrame([{
            "CUT_OFF": "2026-11-23", "SYMBOL": "ABC",
            "SELECTOR": "CURRENT_WINNER_PROB", "WATCH_RANK": 1,
            "BASE_RANK": 2, "SELECTION_SCORE_VALUE": 99.0,
        }]).to_csv(self.picks, index=False)
        pd.DataFrame([
            {"SYMBOL": "ABC", "DATE": d.strftime("%Y-%m-%d"),
             "CLOSE_PRICE": 100, "HIGH_PRICE": h}
            for d, h in zip(self.dates, [100, 106, 108, 112, 115, 122])
        ]).to_csv(self.prices, index=False)

    def tearDown(self):
        self.tmp.cleanup()

    def write_manifest(self):
        self.manifest.write_text(json.dumps({
            "calendar_type": "official_nse", "version": "fixture-v1",
            "source": "synthetic test fixture",
            "source_url": "https://www.nseindia.com/",
            "retrieved_at": "2026-12-01T00:00:00Z",
            "sha256": hashlib.sha256(self.sessions.read_bytes()).hexdigest(),
        }), encoding="utf-8")

    def test_tracker_required_pick_columns_fail_closed(self):
        pd.DataFrame([{"CUT_OFF": "2026-11-23", "SYMBOL": "ABC"}]).to_csv(
            self.picks, index=False
        )
        with self.assertRaisesRegex(SystemExit, "Picks missing columns"):
            run_tracker(self.picks, self.prices, self.ledger,
                        self.sessions, self.manifest)

    def test_tracker_required_price_columns_fail_closed(self):
        pd.DataFrame([{"DATE": "2026-11-23", "SYMBOL": "ABC"}]).to_csv(
            self.prices, index=False
        )
        with self.assertRaisesRegex(SystemExit, "Prices missing columns"):
            run_tracker(self.picks, self.prices, self.ledger,
                        self.sessions, self.manifest)

    def test_unsupported_selector_does_not_silently_pass(self):
        picks = pd.read_csv(self.picks)
        picks["SELECTOR"] = "UNREGISTERED_SELECTOR"
        picks.to_csv(self.picks, index=False)
        with self.assertRaisesRegex(SystemExit, "No rows for frozen selectors"):
            run_tracker(self.picks, self.prices, self.ledger,
                        self.sessions, self.manifest)

    def test_duplicate_pick_key_rejected(self):
        picks = pd.read_csv(self.picks)
        pd.concat([picks, picks], ignore_index=True).to_csv(self.picks, index=False)
        with self.assertRaisesRegex(SystemExit, "Duplicate pick keys"):
            run_tracker(self.picks, self.prices, self.ledger,
                        self.sessions, self.manifest)

    def test_missing_manifest_provenance_rejected(self):
        self.manifest.write_text(json.dumps({"calendar_type": "official_nse"}))
        with self.assertRaisesRegex(SystemExit, "manifest missing provenance"):
            load_session_spine(self.sessions, self.manifest)

    def test_duplicate_calendar_dates_rejected(self):
        pd.DataFrame({"DATE": ["2026-11-23", "2026-11-23"]}).to_csv(
            self.sessions, index=False
        )
        self.write_manifest()
        with self.assertRaisesRegex(SystemExit, "duplicate dates"):
            load_session_spine(self.sessions, self.manifest)

    def test_unsorted_calendar_dates_rejected(self):
        pd.DataFrame({"DATE": ["2026-11-25", "2026-11-23"]}).to_csv(
            self.sessions, index=False
        )
        self.write_manifest()
        with self.assertRaisesRegex(SystemExit, "not strictly chronological"):
            load_session_spine(self.sessions, self.manifest)

    def test_missing_horizon_rows_remain_unknown_not_false(self):
        prices = pd.read_csv(self.prices)
        prices = prices[prices["DATE"] != "2026-11-25"]
        result = outcome(prices, "2026-11-23", "ABC",
                         load_session_spine(self.sessions, self.manifest))
        self.assertIs(result["MATURED_T1"], False)
        self.assertIsNone(result["T1_HIGH_PCT"])
        self.assertNotIn("T5_H1_HIT", result)
        self.assertIs(result["MATURED_T3"], False)
        self.assertIsNone(result["T3_HIGH_PCT"])
        self.assertNotIn("T10_H3_HIT", result)
        self.assertIs(result["MATURED_T5"], False)
        self.assertIsNone(result["T5_HIGH_PCT"])
        self.assertNotIn("T20_H5_HIT", result)

    def test_invalid_future_high_blocks_instead_of_becoming_a_miss(self):
        prices = pd.read_csv(self.prices)
        prices.loc[prices["DATE"] == "2026-11-25", "HIGH_PRICE"] = 0
        with self.assertRaisesRegex(ValueError, "invalid HIGH_PRICE"):
            outcome(prices, "2026-11-23", "ABC",
                    load_session_spine(self.sessions, self.manifest))

    def test_completed_horizons_emit_expected_hit_flags(self):
        result = outcome(pd.read_csv(self.prices), "2026-11-23", "ABC",
                         load_session_spine(self.sessions, self.manifest))
        self.assertTrue(result["MATURED_T1"])
        self.assertTrue(result["T5_H1_HIT"])
        self.assertTrue(result["MATURED_T3"])
        self.assertTrue(result["T10_H3_HIT"])
        self.assertTrue(result["MATURED_T5"])
        self.assertFalse(result["T20_H5_HIT"])

    def test_tracker_output_key_and_required_columns(self):
        result = run_tracker(self.picks, self.prices, self.ledger,
                             self.sessions, self.manifest)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[["CUT_OFF", "SYMBOL", "SELECTOR"]].duplicated().sum(), 0)
        for field in ("PICK_SOURCE_SHA256", "MATURED_T1", "MATURED_T3",
                      "MATURED_T5", "T1_OUTCOME_LAST_DATE",
                      "T3_OUTCOME_LAST_DATE", "T5_OUTCOME_LAST_DATE"):
            self.assertIn(field, result.columns)
        self.assertEqual(result.iloc[0]["PICK_SOURCE_SHA256"],
                         hashlib.sha256(self.picks.read_bytes()).hexdigest())

    def test_hidden_winner_consumer_declares_required_source_fields(self):
        source = HIDDEN_SOURCE.read_text(encoding="utf-8")
        for field in ("CUT_OFF", "SYMBOL", "RANKING_SCORE",
                      "FUT3_HIGH_PCT", "FUT5_HIGH_PCT"):
            self.assertIn(f'"{field}"', source)
        self.assertIn("PROSPECTIVE_UNRESOLVED", source)
        self.assertIn("Only the historical diagnostic file contains outcomes", source)

    def test_selector_experiment_declares_required_source_fields(self):
        source = EXPERIMENT_SOURCE.read_text(encoding="utf-8")
        for field in ("CUT_OFF", "SYMBOL", "RANKING_SCORE",
                      "WINNER_PROBABILITY_PCTL", "P10_H3_PCTL",
                      "P20_H5_PCTL", "FUT3_HIGH_PCT", "FUT5_HIGH_PCT"):
            self.assertIn(f'"{field}"', source)
        self.assertIn("PROSPECTIVE_UNRESOLVED", source)
        self.assertIn("exploratory", source.lower())

    def test_prospective_pick_schema_is_label_free(self):
        source = TRACKER_SOURCE.read_text(encoding="utf-8")
        for field in ("CUT_OFF", "SYMBOL", "SELECTOR", "WATCH_RANK",
                      "BASE_RANK", "SELECTION_SCORE_VALUE"):
            self.assertIn(f'"{field}"', source)
        # The tracker consumes prospective ranking fields; future outcomes are
        # separately calculated only after the cutoff and calendar maturity checks.
        self.assertIn("expected = sessions[start + 1:start + h + 1]", source)
        self.assertIn("if len(expected) != h or any(day not in rows.index for day in expected)", source)


if __name__ == "__main__":
    unittest.main()
