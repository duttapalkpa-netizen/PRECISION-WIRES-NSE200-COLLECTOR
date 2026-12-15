import unittest
from datetime import date
from qa.part25_calendar_audit import expected_class

class CalendarClassificationTests(unittest.TestCase):
    def test_official_weekday_holiday(self):
        self.assertEqual(expected_class(date(2026,11,24)), "OFFICIAL_WEEKDAY_HOLIDAY")
    def test_union_budget_sunday_is_session(self):
        self.assertEqual(expected_class(date(2026,2,1)), "SPECIAL_WEEKEND_SESSION")
    def test_muhurat_sunday_is_session(self):
        self.assertEqual(expected_class(date(2026,11,8)), "SPECIAL_WEEKEND_SESSION")
    def test_ordinary_saturday_is_not_session(self):
        self.assertEqual(expected_class(date(2026,11,21)), "WEEKEND_NO_REGULAR_SESSION")
    def test_ordinary_weekday_is_session(self):
        self.assertEqual(expected_class(date(2026,11,20)), "REGULAR_WEEKDAY_SESSION")
    def test_jan15_amendment_holiday(self):
        self.assertEqual(expected_class(date(2026,1,15)), "OFFICIAL_WEEKDAY_HOLIDAY")

if __name__ == "__main__":
    unittest.main()
