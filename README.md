# Syllabus to Calendar

A local Python app that extracts assignment, quiz, and exam dates from English syllabus text, lets students review and edit events, and downloads an `.ics` calendar file.

## Run

Requires Python 3.9 or newer. From this project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the local URL printed in the terminal. No API key, model download, or calendar account is needed.

## Use

1. Enter an optional course name and a default year.
2. Paste English text, with one event per line.
3. Select **Extract Events**.
4. Review the source text and edit titles, categories, and dates. Uncheck Include or delete rows to exclude events.
5. Download the calendar and import it into your calendar app.

Example (default year 2026):

```text
Assignment 1 due November 12, 2026.
Quiz 2: Nov 19.
Final exam: 12/10.
```

Numeric dates use month/day. Dates without years use your selected year. Exports are all-day events; repeated imports may create duplicates.

## Limitations

Rule-based extraction supports month names, month/day dates, and ISO dates. It does not use an LLM. Lines must mention an assignment, homework, quiz, or exam. Relative, missing, invalid, or multiple dates require manual correction. Multiple events on one line should be split into separate input lines. PDF uploads, recurring events, times, and direct calendar integrations are outside the MVP. Always check the original syllabus.

Input stays in the local app session. The app does not write syllabus text to disk. Downloads are saved only when you choose to save them. Avoid committing personal syllabi or calendars.

## Checks

```bash
python -m unittest discover -s tests -v
```

Tests cover supported dates, leap years, review cases, corrections, exclusions, and calendar serialization including exclusive all-day end dates. See SPEC.md for acceptance criteria and AGENTS.md for contribution instructions.

## Status

MVP implemented locally. Calendar import in Apple Calendar or Google Calendar still needs a manual check.
