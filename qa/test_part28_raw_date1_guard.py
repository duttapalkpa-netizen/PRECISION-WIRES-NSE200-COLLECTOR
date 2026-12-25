import json
import tempfile
import unittest
from pathlib import Path
from qa.part28_raw_date1_guard import audit_archive


class Part28RawDate1GuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.raw = self.root / "raw"
        self.raw.mkdir()
        self.calendar = self.root / "calendar.csv"
        self.manifest = self.root / "manifest.json"
        self.write_calendar([
            ("2026-02-01", True),
            ("2026-02-02", True),
            ("2026-02-03", False),
            ("2026-02-04", True),
        ])

    def tearDown(self):
        self.tmp.cleanup()

    def write_calendar(self, rows):
        self.calendar.write_text("date,expected_index_observation\n" + "".join(f"{d},{str(flag).lower()}\n" for d, flag in rows))

    def write_raw(self, stamp, date1_values):
        p = self.raw / f"sec_bhavdata_full_{stamp}.csv"
        p.write_text("SYMBOL,SERIES,DATE1,CLOSE_PRICE\n" + "".join(f"AAA,EQ,{d},100\n" for d in date1_values))
        return p.name

    def write_manifest(self, entries):
        self.manifest.write_text(json.dumps({"entries": entries}))

    def entry(self, trade_date, filename):
        return {"trade_date": trade_date, "retained_file": f"data/raw/{filename}"}

    def test_exact_date_and_special_sunday_session_pass(self):
        name = self.write_raw("01022026", ["01-Feb-2026"])
        self.write_manifest([self.entry("2026-02-01", name)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["unique_actual_DATE1_dates"], 1)

    def test_holiday_prior_session_file_rejected(self):
        name = self.write_raw("03022026", ["02-Feb-2026"])
        self.write_manifest([self.entry("2026-02-03", name)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("raw DATE1" in e["error"] for e in result["errors"]))

    def test_filename_manifest_mismatch_rejected(self):
        name = self.write_raw("04022026", ["04-Feb-2026"])
        self.write_manifest([self.entry("2026-02-02", name)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("filename date" in e["error"] for e in result["errors"]))

    def test_duplicate_actual_session_across_files_rejected(self):
        a = self.write_raw("02022026", ["02-Feb-2026"])
        b = self.write_raw("04022026", ["02-Feb-2026"])
        self.write_manifest([self.entry("2026-02-02", a), self.entry("2026-02-04", b)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["duplicate_actual_DATE1_groups"], 1)

    def test_multiple_date1_values_within_one_file_rejected(self):
        name = self.write_raw("02022026", ["02-Feb-2026", "04-Feb-2026"])
        self.write_manifest([self.entry("2026-02-02", name)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("not singular" in e["error"] for e in result["errors"]))

    def test_non_session_date_rejected_even_if_filename_matches(self):
        name = self.write_raw("03022026", ["03-Feb-2026"])
        self.write_manifest([self.entry("2026-02-03", name)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("not an expected exchange session" in e["error"] for e in result["errors"]))

    def test_missing_date1_column_rejected(self):
        name = "sec_bhavdata_full_02022026.csv"
        (self.raw / name).write_text("SYMBOL,SERIES,CLOSE_PRICE\nAAA,EQ,100\n")
        self.write_manifest([self.entry("2026-02-02", name)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("missing DATE1" in e["error"] for e in result["errors"]))

    def test_missing_special_weekend_session_is_hard_failure(self):
        a = self.write_raw("01022026", ["01-Feb-2026"])
        b = self.write_raw("04022026", ["04-Feb-2026"])
        self.write_manifest([self.entry("2026-02-01", a), self.entry("2026-02-04", b)])
        result = audit_archive(self.raw, self.manifest, self.calendar)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["missing_expected_sessions_within_manifest_span"], ["2026-02-02"])
        self.assertTrue(any("expected exchange session missing" in e["error"] for e in result["errors"]))

    def test_duplicate_calendar_date_is_hard_error(self):
        self.write_calendar([("2026-02-01", True), ("2026-02-01", True)])
        name = self.write_raw("01022026", ["01-Feb-2026"])
        self.write_manifest([self.entry("2026-02-01", name)])
        with self.assertRaisesRegex(ValueError, "duplicate calendar date"):
            audit_archive(self.raw, self.manifest, self.calendar)


if __name__ == "__main__":
    unittest.main()
