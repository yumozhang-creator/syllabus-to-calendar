from datetime import date
import streamlit as st
from syllabus_parser import extract_events, validate_events
from calendar_export import export_calendar

st.set_page_config(page_title="Syllabus to Calendar", page_icon="📅", layout="wide")
st.title("📅 Syllabus to Calendar")
st.write("Turn course deadlines into a calendar you can check and download.")
st.caption("Runs locally • No account or API key • English text • All-day events")
left, right = st.columns([3, 1])
course = left.text_input("Course name (optional)", placeholder="DS219")
year = right.number_input("Default year", min_value=1900, max_value=2100, value=date.today().year)
st.info("Use one event per line. Numeric dates use month/day. Dates without a year use your default year. Relative dates need manual review.")
with st.expander("See an example"):
    st.code("Assignment 1 due November 12, 2026.\nQuiz 2: Nov 19.\nFinal exam: 12/10.", language=None)
text = st.text_area("Paste syllabus text", height=220, placeholder="Assignment 1 due November 12, 2026.", key="syllabus")
if st.button("Extract Events", type="primary"):
    st.session_state.rows = extract_events(text, int(year))
    st.session_state.revision = st.session_state.get("revision", 0) + 1
    st.session_state.extracted_input = (text, year)
if "rows" in st.session_state:
    rows = st.session_state.rows
    if st.session_state.get("extracted_input") != (text, year):
        st.warning("Input or default year changed. Click Extract Events to update the table.")
    if not rows:
        st.warning("No events found. Paste lines mentioning assignments, homework, quizzes, or exams.")
    else:
        st.subheader("Review your events")
        st.write("Edit titles and dates below. Uncheck Include or delete a row to exclude it. Dates must use YYYY-MM-DD.")
        edited = st.data_editor(rows, num_rows="dynamic", hide_index=True, width="stretch",
            key=f"events_{st.session_state.revision}", disabled=["Source", "Review note"],
            column_config={"Include": st.column_config.CheckboxColumn(default=True),
                "Category": st.column_config.SelectboxColumn(options=["Assignment", "Quiz", "Exam"]),
                "Date": st.column_config.TextColumn(help="YYYY-MM-DD, for example 2026-11-12"),
                "Review note": st.column_config.TextColumn(help="Original extraction warning; a corrected valid date resolves it.")})
        selected, errors = validate_events(edited)
        for error in errors:
            st.error(error)
        if selected and not errors:
            st.success(f"{len(selected)} event(s) ready. Verify every date against your syllabus before importing.")
        elif not errors:
            st.info("Select at least one valid event to export.")
        payload = export_calendar(selected, course) if selected and not errors else b""
        st.download_button("Download .ics calendar", payload, file_name="course-deadlines.ics",
            mime="text/calendar", disabled=not bool(payload))
        st.caption("Import the downloaded file into Apple Calendar or Google Calendar. Reimporting may create duplicates.")
