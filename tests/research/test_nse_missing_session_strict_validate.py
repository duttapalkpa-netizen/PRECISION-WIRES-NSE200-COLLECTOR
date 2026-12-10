import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "research" / "nse_missing_sessions"))
from strict_validate import validate_csv_payload, build_manifest_record

HEADER = "SYMBOL,SERIES,DATE1,CLOSE_PRICE,DELIV_QTY,DELIV_PER,EXTRA\n"
def payload(date_value="2026-02-02", rows=80, header=HEADER):
    return (header + "".join(f"STOCK{i},EQ,{date_value},100.5,1000,45.0,x\n" for i in range(rows))).encode()

class StrictNSESessionValidationTests(unittest.TestCase):
    def test_exact_requested_date_passes_and_hashes(self):
        result = validate_csv_payload(payload(), "2026-02-02")
        self.assertEqual(result["eq_rows"], 80)
        self.assertEqual(len(result["sha256"]), 64)
        self.assertGreater(result["byte_count"], 1000)
    def test_wrong_date_fails(self):
        with self.assertRaisesRegex(ValueError, "DATE1 mismatch"):
            validate_csv_payload(payload("2026-02-01"), "2026-02-02")
    def test_blank_date_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "source date is blank"):
            validate_csv_payload(payload(""), "2026-02-02")
    def test_unparseable_date_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "unparseable source date"):
            validate_csv_payload(payload("not-a-date"), "2026-02-02")
    def test_each_required_header_is_mandatory(self):
        weak = "SYMBOL,SERIES,DATE1\n" + "".join(f"S{i},EQ,2026-02-02\n" for i in range(80))
        with self.assertRaisesRegex(ValueError, "missing required headers"):
            validate_csv_payload(weak.encode(), "2026-02-02")
    def test_no_eq_rows_fails(self):
        data = (HEADER + "STOCK1,BE,2026-02-02,100,100,40,x\n" * 80).encode()
        with self.assertRaisesRegex(ValueError, "no EQ rows"):
            validate_csv_payload(data, "2026-02-02")
    def test_delivery_percent_range_fails(self):
        data = (HEADER + "STOCK1,EQ,2026-02-02,100,100,140,x\n" * 80).encode()
        with self.assertRaisesRegex(ValueError, "DELIV_PER outside"):
            validate_csv_payload(data, "2026-02-02")
    def test_manifest_requires_official_https_host_and_utc(self):
        raw = payload()
        with self.assertRaisesRegex(ValueError, "official NSE host"):
            build_manifest_record(raw, "2026-02-02", "https://example.com/file.csv", "2026-12-10T00:00:00Z")
        with self.assertRaisesRegex(ValueError, "timezone-aware UTC"):
            build_manifest_record(raw, "2026-02-02", "https://nsearchives.nseindia.com/file.csv", "2026-12-10T00:00:00")
    def test_manifest_records_provenance_bytes_and_hash(self):
        record = build_manifest_record(payload(), "2026-02-02", "https://nsearchives.nseindia.com/file.csv", "2026-12-10T00:00:00Z")
        self.assertEqual(record["source_url"], "https://nsearchives.nseindia.com/file.csv")
        self.assertEqual(record["retrieved_at_utc"], "2026-12-10T00:00:00Z")
        self.assertEqual(len(record["sha256"]), 64)

if __name__ == "__main__":
    unittest.main()
