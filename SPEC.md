# Syllabus to Calendar — MVP Specification

## Goal
Help students convert syllabus text into calendar events for assignments, quizzes, and exams.

## Target User
A student who wants to avoid manually copying course deadlines into a calendar.

## Planned Technology
- Python
- Streamlit for the user interface
- A date extraction module
- An iCalendar library for .ics export

The MVP may use rule-based extraction. An LLM is optional and must not be required to run the basic application.

## User Workflow
1. Paste English syllabus text.
2. Enter a course name and select a default year.
3. Click Extract Events.
4. Review the extracted events in an editable table.
5. Edit titles and dates, or remove unwanted events.
6. Download the reviewed events as an .ics file.

## Functional Requirements
- Accept pasted plain text.
- Identify assignments, quizzes, and exams with explicit dates.
- Support at least `November 12, 2026`, `Nov 12`, and `11/12`.
- Interpret numeric dates as month/day and explain this convention in the interface.
- Use the selected default year when a date has no year.
- Show each event's title, category, date, and source text.
- Let users edit event titles, categories, and dates, and remove events.
- Flag ambiguous or invalid dates for review rather than silently guessing.
- Export valid, reviewed events as all-day calendar events.
- Generate a separate .ics event for each selected row.
- Require no calendar account or API key.

## Acceptance Criteria
1. Given this input and default year 2026:
   - Assignment 1 due November 12, 2026.
   - Quiz 2: Nov 19.
   - Final exam: 12/10.
   
   The application produces three events dated 2026-11-12, 2026-11-19, and 2026-12-10.

2. Editing an event's title or date changes the exported event.

3. Removing an event excludes it from the export.

4. Empty input or text without supported dated events shows a helpful message and does not crash.

5. Invalid dates such as February 30 are flagged and cannot be exported until corrected or removed.

6. Text such as "quiz next Friday" is identified as needing manual review rather than assigned an invented date.

7. Export is disabled when no valid events are selected.

8. The downloaded .ics file can be imported into a calendar application with the expected event titles and dates. An all-day event occupies exactly its intended date.

## Out of Scope
- PDF or image uploads
- Handwritten text recognition
- Recurring event rules
- Automatic interpretation of relative dates
- Time-specific events and time zone conversion
- Calendar account integration
- Automatic updates when a syllabus changes

## Privacy
Process syllabus text locally for the MVP. Do not retain input text or exported calendars after the session unless the user explicitly saves them. Do not commit personal syllabi or calendar files to GitHub.

## Validation Plan
- Unit-test date extraction, invalid dates, and default-year handling.
- Test .ics export after editing and deleting events.
- Manually test the complete workflow and import a sample .ics file into a calendar.
- Record actual test results and known limitations in the README.

## Current Status
Planning stage. These requirements describe intended behavior, not completed functionality.
