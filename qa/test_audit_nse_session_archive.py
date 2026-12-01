import csv
import hashlib
import io
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from qa.audit_nse_session_archive import audit_zip


def make_artifact(path: Path, pairs):
    entries = []
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for requested, internal in pairs:
            name = f"data/raw/sec_bhavdata_full_{requested.replace('-', '')}.csv"
            payload = f"SYMBOL,SERIES,DATE1,CLOSE_PRICE\nABC,EQ,{internal},100\n".encode()
            archive.writestr(name, payload)
            entries.append({
                "trade_date": requested,
                "retained_file": name,
                "retained_bytes": len(payload),
                "retained_sha256": hashlib.sha256(payload).hexdigest(),
                "source_bytes": len(payload),
                "source_sha256": hashlib.sha256(payload).hexdigest(),
            })
        archive.writestr(
            "data/raw/acquisition_manifest.json",
            json.dumps({"entries": entries}),
        )


class SessionArchiveAuditTests(unittest.TestCase):
    def test_two_distinct_valid_sessions_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "valid.zip"
            make_artifact(path, [
                ("2026-02-17", "17-Feb-2026"),
                ("2026-02-18", "18-Feb-2026"),
            ])
            result = audit_zip(str(path), expected_sessions=2)
            self.assertEqual(result["status"], "PASS")
            self.assertEqual(result["unique_observed_dates"], 2)
            self.assertEqual(result["date_mismatches"], 0)

    def test_holiday_stale_previous_session_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "holiday.zip"
            make_artifact(path, [
                ("2026-03-03", "02-Mar-2026"),
                ("2026-03-04", "04-Mar-2026"),
            ])
            result = audit_zip(str(path), expected_sessions=2)
            self.assertEqual(result["status"], "BLOCKED")
            self.assertEqual(result["date_mismatches"], 1)
            self.assertEqual(result["official_holiday_requests"], 1)

    def test_duplicate_internal_dates_are_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "duplicate.zip"
            make_artifact(path, [
                ("2026-02-17", "17-Feb-2026"),
                ("2026-02-18", "17-Feb-2026"),
            ])
            result = audit_zip(str(path), expected_sessions=2)
            self.assertEqual(result["status"], "BLOCKED")
            self.assertTrue(any("duplicate internal observed" in e for e in result["errors"]))

    def test_missing_manifest_payload_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "missing.zip"
            with zipfile.ZipFile(path, "w") as archive:
                archive.writestr("data/raw/acquisition_manifest.json", '{"entries":[]}')
            result = audit_zip(str(path), expected_sessions=1)
            self.assertEqual(result["status"], "BLOCKED")
            self.assertTrue(any("manifest entries" in e for e in result["errors"]))


if __name__ == "__main__":
    unittest.main()
