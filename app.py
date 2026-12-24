
import streamlit as st

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyMate AI")
st.subheader("Your personal smart study companion")
st.write("Plan smarter. Track progress. Stay ahead of deadlines.")

st.divider()

st.header("🚨 Deadline Rescue")

st.write(
    "Enter one subject per line using this format:"
)
st.code(
    "Mathematics, 5, 10, 3\n"
    "Science, 8, 12, 4\n"
    "English, 3, 6, 2"
)

st.caption(
    "Format: Subject, days left, total topics, completed topics"
)

subject_text = st.text_area(
    "Your subjects",
    placeholder="Mathematics, 5, 10, 3\nScience, 8, 12, 4",
    height=140
)

hours = st.slider(
    "Available study hours per day",
    min_value=1.0,
    max_value=8.0,
    value=2.0,
    step=0.5
)

if st.button("✨ Generate My Study Plan", type="primary"):

    subjects = []
    errors = []

    for line_number, line in enumerate(
        subject_text.strip().splitlines(), start=1
    ):
        if not line.strip():
            continue

        parts = [part.strip() for part in line.split(",")]

        if len(parts) != 4:
            errors.append(
                f"Line {line_number}: Enter all four values."
            )
            continue

        name = parts[0]

        try:
            days = int(parts[1])
            total = int(parts[2])
            completed = int(parts[3])
        except ValueError:
            errors.append(
                f"Line {line_number}: Days and topics must be numbers."
            )
            continue

        if not name:
            errors.append(f"Line {line_number}: Subject name is missing.")
        elif days < 1 or total < 1:
            errors.append(
                f"Line {line_number}: Days and total topics must be positive."
            )
        elif completed < 0 or completed > total:
            errors.append(
                f"Line {line_number}: Completed topics must be between 0 and total topics."
            )
        else:
            remaining = total - completed
            score = remaining / days

            subjects.append({
                "name": name,
                "days": days,
                "total": total,
                "completed": completed,
                "remaining": remaining,
                "score": score
            })

    if errors:
        for error in errors:
            st.error(error)

    elif not subjects:
        st.warning("Please enter at least one subject.")

    else:
        subjects.sort(
            key=lambda subject: subject["score"],
            reverse=True
        )

        total_score = sum(
            subject["score"] for subject in subjects
        )

        st.success("Your study plan is ready!")

        st.header("📊 Your Progress")

        completed_all = sum(
            subject["completed"] for subject in subjects
        )

        total_all = sum(
            subject["total"] for subject in subjects
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Subjects", len(subjects))
        col2.metric("Topics completed", completed_all)
        col3.metric("Topics remaining", total_all - completed_all)

        overall_progress = completed_all / total_all

        st.progress(overall_progress)
        st.write(
            f"Overall progress: {overall_progress * 100:.1f}%"
        )

        st.divider()

        st.header("📌 Subject Priority Ranking")

        for rank, subject in enumerate(subjects, start=1):
            st.subheader(
                f"{rank}. {subject['name']}"
            )

            st.write(
                f"Days left: {subject['days']} | "
                f"Completed: {subject['completed']} | "
                f"Remaining: {subject['remaining']}"
            )

            progress = (
                subject["completed"] / subject["total"]
            )

            st.progress(progress)

            st.caption(
                f"Progress: {progress * 100:.1f}%"
            )

        st.divider()

        st.header("📅 Your Daily Study Schedule")

        st.write(f"Available time: **{hours} hours per day**")

        if total_score == 0:
            st.success("Congratulations! All topics are completed.")
        else:
            for subject in subjects:
                allocated = (
                    hours * subject["score"] / total_score
                )

                st.write(
                    f"**{subject['name']}** — "
                    f"{allocated:.2f} hours per day"
                )

        st.divider()

        st.header("💡 Smart Study Tips")

        st.write("- Start with the highest-priority subject.")
        st.write("- Break large topics into smaller tasks.")
        st.write("- Take short breaks between study sessions.")
        st.write("- Update completed topics regularly.")
        st.write("- Review previously studied topics.")

        st.caption(
            "Priority is calculated using remaining topics "
            "divided by days left. The schedule is a suggested "
            "allocation, not a guaranteed exam plan."
        )

st.divider()
st.caption("Made with ❤️ for students | StudyMate AI")
