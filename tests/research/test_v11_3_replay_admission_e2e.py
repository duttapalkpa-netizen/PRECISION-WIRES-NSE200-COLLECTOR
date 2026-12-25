"""Part-82 end-to-end admission validator tests using synthetic software fixtures only.

These fixtures are not market data, NSE records, permission evidence, or backtest results.
"""
import copy
import unittest

from pipeline.v11_3_replay_admission import validate_replay_admission

HASH = "a" * 64


def fixture():
    signal = {
        "cutoff_date": "2026-01-05", "symbol": "TEST", "series": "EQ",
        "isin": "TEST00000001", "signal_timestamp": "2026-01-05T15:30:00+05:30",
    }
    record = {
        "signal": signal,
        "pit_rows": [{
            "symbol": "TEST", "series": "EQ", "isin": "TEST00000001",
            "effective_from": "2025-01-01", "effective_to": None,
            "active": True, "eligible": True,
            "identity_source_status": "VERIFIED_PRIMARY", "source_sha256": HASH,
        }],
        "feature_lineage": [{
            "feature_name": "close",
            "max_source_timestamp": "2026-01-05T15:29:00+05:30",
            "available_at": "2026-01-05T15:29:30+05:30",
            "source_sha256": HASH, "source_ref": "fixture://feature/close",
        }],
    }
    admission = {
        "schema_version": "1.0",
        "use_authorization_status": "VERIFIED_WRITTEN_PERMISSION",
        "permission_evidence": {
            "verification_status": "VERIFIED_PRIMARY_DOCUMENT",
            "scope": "SPECULATIVE_RESEARCH_SIMULATION",
            "issuer": "Fixture Issuer", "document_ref": "fixture://permission",
            "document_sha256": HASH, "valid_from": "2026-01-01", "valid_to": "2026-12-31",
        },
        "official_calendar_receipt": {
            "verification_status": "VERIFIED_PRIMARY_BYTES",
            "source_ref": "fixture://calendar", "source_url": "https://fixture.invalid/calendar",
            "source_sha256": HASH, "byte_count": 128,
        },
        "date_window": {"start_date": "2026-01-05", "end_date": "2026-01-06"},
        "official_sessions": ["2026-01-05", "2026-01-06"],
        "signals": [record],
    }
    return admission, ["2026-01-05", "2026-01-06"], [
        ("2026-01-05", "TEST", "EQ", "TEST00000001")
    ]


class ReplayAdmissionEndToEndTests(unittest.TestCase):
    def test_complete_fixture_passes(self):
        admission, observed, keys = fixture()
        result = validate_replay_admission(admission, observed, keys)
        self.assertEqual(result, {
            "status": "PASS", "sessions": 2, "signals": 1,
            "authorization": "VERIFIED_WRITTEN_PERMISSION",
        })

    def test_permission_absent_fails_closed(self):
        a, observed, keys = fixture()
        a["use_authorization_status"] = "NOT_ESTABLISHED"
        with self.assertRaisesRegex(ValueError, "written permission"):
            validate_replay_admission(a, observed, keys)

    def test_permission_scope_mismatch_fails_closed(self):
        a, observed, keys = fixture()
        a["permission_evidence"]["scope"] = "DATA_DOWNLOAD_ONLY"
        with self.assertRaisesRegex(ValueError, "scope"):
            validate_replay_admission(a, observed, keys)

    def test_calendar_hash_invalid_fails_closed(self):
        a, observed, keys = fixture()
        a["official_calendar_receipt"]["source_sha256"] = "bad"
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            validate_replay_admission(a, observed, keys)

    def test_session_spine_mismatch_fails_closed(self):
        a, observed, keys = fixture()
        with self.assertRaisesRegex(ValueError, "session spine mismatch"):
            validate_replay_admission(a, ["2026-01-05"], keys)

    def test_ambiguous_pit_identity_fails_closed(self):
        a, observed, keys = fixture()
        row = copy.deepcopy(a["signals"][0]["pit_rows"][0])
        a["signals"][0]["pit_rows"].append(row)
        with self.assertRaisesRegex(ValueError, "exactly one effective row"):
            validate_replay_admission(a, observed, keys)

    def test_lookahead_feature_availability_fails_closed(self):
        a, observed, keys = fixture()
        a["signals"][0]["feature_lineage"][0]["available_at"] = "2026-01-05T15:31:00+05:30"
        with self.assertRaisesRegex(ValueError, "look-ahead"):
            validate_replay_admission(a, observed, keys)

    def test_signal_key_mismatch_fails_closed(self):
        a, observed, keys = fixture()
        wrong_keys = [("2026-01-05", "OTHER", "EQ", "TEST00000001")]
        with self.assertRaisesRegex(ValueError, "signal-key mismatch"):
            validate_replay_admission(a, observed, wrong_keys)


if __name__ == "__main__":
    unittest.main(verbosity=2)
