"""CSV/JSON sidecar parity tests; synthetic software fixtures only."""
import csv
import json
import tempfile
import unittest
from pathlib import Path
from qa.part48_csv_json_parity import export_sidecar, verify_parity, SCHEMA_VERSION


class Part48CsvJsonParityTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.csv_path = self.root / "ledger.csv"
        self.json_path = self.root / "ledger.json"
        with self.csv_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["CUT_OFF", "SYMBOL", "HIT", "OUTCOME"])
            writer.writerow(["2026-11-23", "ABC", "true", ""])
            writer.writerow(["2026-11-24", "XYZ", "false", "UNKNOWN"])

    def tearDown(self):
        self.tmp.cleanup()

    def test_export_and_verify_round_trip(self):
        export_sidecar(self.csv_path, self.json_path)
        result = verify_parity(self.csv_path, self.json_path)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["row_count"], 2)
        payload = json.loads(self.json_path.read_text())
        self.assertEqual(payload["schema_version"], SCHEMA_VERSION)
        self.assertIsNone(payload["rows"][0]["OUTCOME"])

    def test_changed_csv_fails_provenance_hash(self):
        export_sidecar(self.csv_path, self.json_path)
        with self.csv_path.open("a", encoding="utf-8") as f:
            f.write("2026-11-25,QWE,true,\n")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            verify_parity(self.csv_path, self.json_path)

    def test_changed_json_row_fails_parity(self):
        export_sidecar(self.csv_path, self.json_path)
        payload = json.loads(self.json_path.read_text())
        payload["rows"][0]["SYMBOL"] = "TAMPERED"
        self.json_path.write_text(json.dumps(payload))
        with self.assertRaisesRegex(ValueError, "row values"):
            verify_parity(self.csv_path, self.json_path)

    def test_duplicate_csv_headers_fail_closed(self):
        self.csv_path.write_text("SYMBOL,SYMBOL\nABC,XYZ\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate column"):
            export_sidecar(self.csv_path, self.json_path)

if __name__ == "__main__":
    unittest.main()
