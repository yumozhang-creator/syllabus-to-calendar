"""Extract explicit dates from individual syllabus lines without guessing."""
import re
from datetime import date

MONTHS = {name: i for i, name in enumerate(
    ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"], 1)}
MONTHS.update({name[:3]: number for name, number in list(MONTHS.items())})
MONTHS["sept"] = 9
MONTH = "|".join(sorted(MONTHS, key=len, reverse=True))
DATE = re.compile(
    rf"\b(?:(?P<month>{MONTH})\.?\s+(?P<day>\d{{1,2}})(?:st|nd|rd|th)?(?:,?\s+(?P<year>\d{{4}})\b)?"
    r"|(?P<iso>\d{4}-\d{2}-\d{2})"
    r"|(?P<num_month>\d{1,2})/(?P<num_day>\d{1,2})(?:/(?P<num_year>\d{4}))?)(?![\w/])",
    re.I,
)
CATEGORY = re.compile(r"\b(assignment|homework|quiz|quizzes|exam|examination|midterm|final)\b", re.I)


def extract_events(text, default_year):
    events = []
    for source in text.splitlines():
        source = source.strip()
        category = CATEGORY.search(source)
        if not category:
            continue
        word = category.group().lower()
        kind = "Quiz" if word in ("quiz", "quizzes") else "Assignment" if word in ("assignment", "homework") else "Exam"
        matches = list(DATE.finditer(source))
        parsed, issue = "", "No supported date found; enter a date manually."
        if len(matches) > 1:
            issue = "Multiple dates on this line; review and enter the intended date."
        elif matches:
            match = matches[0]
            try:
                if match['iso']:
                    value = date.fromisoformat(match['iso'])
                else:
                    month = MONTHS[match['month'].lower()] if match['month'] else int(match['num_month'])
                    day = int(match['day'] or match['num_day'])
                    year = int(match['year'] or match['num_year'] or default_year)
                    value = date(year, month, day)
                parsed, issue = value.isoformat(), ""
            except ValueError:
                issue = "Invalid date; correct it before exporting."
        title = source
        if len(matches) == 1:
            title = (source[:matches[0].start()] + source[matches[0].end():]).strip()
            title = re.sub(r"\b(due|on)\s*[:.-]?\s*$", "", title, flags=re.I).strip(" -:.;•")
        events.append({"Include": True, "Title": title or source, "Category": kind,
                       "Date": parsed, "Source": source, "Review note": issue})
    return events


def validate_events(rows):
    selected, errors = [], []
    for index, row in enumerate(rows, 1):
        if not row.get("Include", True):
            continue
        title = str(row.get("Title") or "").strip()
        try:
            value = date.fromisoformat(str(row.get("Date") or ""))
            if value == date.max:
                raise ValueError()
        except ValueError:
            errors.append(f"Row {index}: enter a valid date as YYYY-MM-DD.")
            continue
        if not title:
            errors.append(f"Row {index}: enter an event title.")
            continue
        selected.append({**row, "Title": title, "Date": value})
    return selected, errors
