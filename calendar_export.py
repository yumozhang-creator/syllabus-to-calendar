"""Generate standards-based all-day calendar events."""
from datetime import datetime, timedelta, timezone
from uuid import uuid4
from icalendar import Calendar, Event


def export_calendar(events, course_name=""):
    calendar = Calendar()
    calendar.add("prodid", "-//Syllabus to Calendar//EN")
    calendar.add("version", "2.0")
    for row in events:
        event = Event()
        event.add("uid", f"{uuid4()}@syllabus-to-calendar")
        event.add("dtstamp", datetime.now(timezone.utc))
        title = f"{course_name.strip()}: {row['Title']}" if course_name.strip() else row['Title']
        event.add("summary", title)
        event.add("dtstart", row["Date"])
        event.add("dtend", row["Date"] + timedelta(days=1))
        event.add("description", row.get("Source", ""))
        event.add("categories", row.get("Category", "Assignment"))
        calendar.add_component(event)
    return calendar.to_ical()
