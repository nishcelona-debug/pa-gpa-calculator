import streamlit as st

st.set_page_config(page_title="PA GPA Calculator", layout="centered")

st.markdown("""
    <style>
        header {visibility: hidden;}
        .stDeployButton {display:none;}
    </style>
""", unsafe_allow_html=True)

# -----------------------------
# Semester course setup
# -----------------------------
SEMESTERS = {
    "Spring": [
        {"course": "Health Systems Science I", "credits": 1},
        {"course": "Clinical Medicine I", "credits": 6},
        {"course": "Patient Assessment I", "credits": 4},
        {"course": "Pharmacology I", "credits": 2},
        {"course": "Clinical Anatomy", "credits": 3},
        {"course": "Physiology/Pathophysiology I", "credits": 2},
    ],
    "Summer": [
        {"course": "Health Systems Science II", "credits": 3},
        {"course": "Clinical Medicine II", "credits": 6},
        {"course": "Patient Assessment II", "credits": 3},
        {"course": "Pharmacology II", "credits": 3},
        {"course": "Physiology/Pathophysiology II", "credits": 3},
    ],
    "Fall": [
        {"course": "Clinical Medicine III", "credits": 5},
        {"course": "Pharmacology III", "credits": 2},
        {"course": "Patient Assessment III", "credits": 3},
        {"course": "Emergency Medicine", "credits": 2},
        {"course": "Medical Procedures and Surgery", "credits": 2},
        {"course": "Special Populations", "credits": 4},
    ],
}

# -----------------------------
# Grade conversion helpers
# -----------------------------
def percent_to_letter_and_points(percent: float):
    if percent >= 93:
        return "A", 4.0
    elif percent >= 90:
        return "A-", 3.7
    elif percent >= 87:
        return "B+", 3.3
    elif percent >= 83:
        return "B", 3.0
    elif percent >= 80:
        return "B-", 2.7
    elif percent >= 77:
        return "C+", 2.3
    elif percent >= 73:
        return "C", 2.0
    elif percent >= 70:
        return "C-", 1.7
    elif percent >= 60:
        return "D", 1.0
    else:
        return "F", 0.0


def status_label(percent: float):
    if percent < 73:
        return "Fail Risk"
    elif percent < 80:
        return "Danger Zone"
    else:
        return "Safe"


# -----------------------------
# UI
# -----------------------------
st.title("PA Didactic GPA Calculator")
st.caption("Enter your grades for the selected semester. Nothing is saved.")

semester = st.selectbox(
    "Select semester",
    options=list(SEMESTERS.keys()),
    index=0
)

courses = SEMESTERS[semester]

st.markdown(f"### {semester} Classes")

results = []
total_quality_points = 0.0
total_credits = 0

for i, item in enumerate(courses):
    course_name = item["course"]
    credits = item["credits"]

    st.markdown("---")
    col1, col2, col3 = st.columns([2.6, 1, 1.2])

    with col1:
        grade_percent = st.number_input(
            f"{course_name} grade (%)",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.1,
            key=f"grade_{semester}_{i}"
        )

    with col2:
        st.text_input(
            "Credit Hours",
            value=str(credits),
            disabled=True,
            key=f"credits_{semester}_{i}"
        )

    letter, grade_points = percent_to_letter_and_points(grade_percent)

    with col3:
        st.text_input(
            "Grade Points",
            value=f"{grade_points:.1f}",
            disabled=True,
            key=f"gp_{semester}_{i}"
        )

    quality_points = grade_points * credits
    total_quality_points += quality_points
    total_credits += credits

    results.append({
        "course": course_name,
        "credits": credits,
        "percent": grade_percent,
        "letter": letter,
        "grade_points": grade_points,
        "quality_points": quality_points,
        "status": status_label(grade_percent),
    })

# -----------------------------
# Semester GPA
# -----------------------------
semester_gpa = total_quality_points / total_credits if total_credits > 0 else 0.0

st.markdown("---")
st.subheader("Semester Summary")

summary_col1, summary_col2, summary_col3 = st.columns(3)
summary_col1.metric("Total Credits", total_credits)
summary_col2.metric("Weighted Semester GPA", f"{semester_gpa:.2f}")
summary_col3.metric("Passing GPA Target", "3.00")

# -----------------------------
# Results table
# -----------------------------
st.markdown("### Class Breakdown")

for row in results:
    with st.container():
        left, mid1, mid2, right = st.columns([2.8, 1, 1, 1.2])

        left.write(f"**{row['course']}**")
        mid1.write(f"Credits: **{row['credits']}**")
        mid2.write(f"Grade: **{row['percent']:.1f}%**")
        right.write(f"Letter: **{row['letter']}**")

        st.write(
            f"Grade Points: **{row['grade_points']:.1f}** | "
            f"Quality Points: **{row['quality_points']:.2f}** | "
            f"Status: **{row['status']}**"
        )

        if row["percent"] < 73:
            st.error(f"{row['course']} is below 73% and is currently failing.")
        elif row["percent"] < 80:
            st.warning(f"{row['course']} is between 73% and 79.9%. Passing, but close.")
        else:
            st.success(f"{row['course']} is at 80% or above.")

# -----------------------------
# Footer note
# -----------------------------
st.markdown("---")
st.info(
    "This calculator estimates semester GPA using grade points weighted by credit hours. "
    "It does not save any data."
)
