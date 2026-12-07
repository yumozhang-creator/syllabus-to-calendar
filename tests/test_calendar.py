import unittest
from datetime import date, timedelta
from icalendar import Calendar
from syllabus_parser import extract_events, validate_events
from calendar_export import export_calendar

class CalendarTests(unittest.TestCase):
    def test_required_formats(self):
        rows = extract_events("Assignment 1 due November 12, 2026.\nQuiz 2: Nov 19.\nFinal exam: 12/10.", 2026)
        self.assertEqual([r["Date"] for r in rows], ["2026-11-12", "2026-11-19", "2026-12-10"])
        self.assertEqual(rows[0]["Title"], "Assignment 1")

    def test_review_cases(self):
        rows = extract_events("Quiz February 30\nquiz next Friday\nExam Nov 2 or Nov 9", 2026)
        self.assertTrue(all(not r["Date"] and r["Review note"] for r in rows))
        self.assertEqual(len(validate_events(rows)[1]), 3)

    def test_empty_and_leap_year(self):
        self.assertEqual(extract_events("Office hours Monday", 2026), [])
        self.assertEqual(extract_events("", 2026), [])
        self.assertEqual(extract_events("Quiz Feb 29", 2028)[0]["Date"], "2028-02-29")
        self.assertEqual(extract_events("Quiz Feb 29", 2026)[0]["Date"], "")

    def test_edit_remove_and_roundtrip(self):
        rows = extract_events("Quiz Nov 19\nExam Dec 10", 2026)
        rows[0].update(Title="Revised quiz", Date="2026-12-31")
        rows[1]["Include"] = False
        selected, errors = validate_events(rows)
        self.assertFalse(errors)
        events = Calendar.from_ical(export_calendar(selected, "DS219")).walk("VEVENT")
        self.assertEqual(len(events), 1)
        self.assertEqual(str(events[0]["summary"]), "DS219: Revised quiz")
        self.assertEqual(events[0].decoded("dtstart"), date(2026, 12, 31))
        self.assertEqual(events[0].decoded("dtend"), date(2027, 1, 1))

    def test_correct_invalid_and_empty_selection(self):
        rows = extract_events("Quiz Feb 30", 2026)
        rows[0]["Date"] = "2026-02-28"
        self.assertFalse(validate_events(rows)[1])
        rows[0]["Include"] = False
        self.assertEqual(validate_events(rows), ([], []))
        self.assertEqual(validate_events([]), ([], []))

if __name__ == "__main__":
    unittest.main()
