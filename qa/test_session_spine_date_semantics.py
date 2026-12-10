import unittest

from qa.session_spine_date_semantics import validate_session_records


def row(requested, embedded, digest_char):
    digest = digest_char * 64 if len(digest_char) == 1 else digest_char
    return {
        "requested_date": requested,
        "embedded_date": embedded,
        "sha256": digest,
    }


class SessionSpineDateSemanticsTests(unittest.TestCase):
    def test_clean_200_unique_sessions_pass(self):
        from datetime import date, timedelta
        current = date(2026, 1, 1)
        sessions = []
        while len(sessions) < 200:
            if current.weekday() < 5:
                sessions.append(current.isoformat())
            current += timedelta(days=1)
        records = [row(d, d, f"{i:064x}") for i, d in enumerate(sessions)]
        result = validate_session_records(records, [], expected_sessions=200)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["unique_embedded_dates"], 200)

    def test_manifest_and_embedded_date_mismatch_fails(self):
        result = validate_session_records(
            [row("2026-03-03", "2026-03-02", "a")], [], expected_sessions=1
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("manifest_embedded_date_mismatch" in x for x in result["issues"]))

    def test_official_holiday_fails(self):
        result = validate_session_records(
            [row("2026-03-03", "2026-03-03", "a")],
            ["2026-03-03"], expected_sessions=1
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("official_holiday" in x for x in result["issues"]))

    def test_duplicate_embedded_date_fails(self):
        result = validate_session_records(
            [row("2026-03-02", "2026-03-02", "a"),
             row("2026-03-03", "2026-03-02", "b")],
            [], expected_sessions=2
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("duplicate_embedded_date" in x for x in result["issues"]))

    def test_same_payload_hash_for_different_requested_dates_fails(self):
        result = validate_session_records(
            [row("2026-03-02", "2026-03-02", "a"),
             row("2026-03-03", "2026-03-03", "a")],
            [], expected_sessions=2
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("duplicate_payload_hash_across_dates" in x for x in result["issues"]))

    def test_missing_source_date_or_hash_fails_closed(self):
        result = validate_session_records(
            [{"requested_date": "2026-03-02", "embedded_date": "", "sha256": ""}],
            [], expected_sessions=1
        )
        self.assertEqual(result["status"], "FAIL")
        self.assertTrue(any("missing_or_invalid_embedded_date" in x for x in result["issues"]))
        self.assertTrue(any("missing_or_invalid_sha256" in x for x in result["issues"]))

    def test_188_unique_dates_cannot_pass_as_200(self):
        from datetime import date, timedelta
        current = date(2026, 1, 1)
        sessions = []
        while len(sessions) < 200:
            if current.weekday() < 5:
                sessions.append(current.isoformat())
            current += timedelta(days=1)
        records = [
            row(req, sessions[min(i, 187)], f"{i:064x}")
            for i, req in enumerate(sessions)
        ]
        result = validate_session_records(records, [], expected_sessions=200)
        self.assertEqual(result["status"], "FAIL")
        self.assertEqual(result["unique_embedded_dates"], 188)


if __name__ == "__main__":
    unittest.main()
