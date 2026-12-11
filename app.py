
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
BASE_DIR = Path(__file__).parent
DATA_PATH = BASE_DIR / "Data" / "cleaned_student_data.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_PATH)

    numeric_cols = [
        "Python", "DBMS", "DSA",
        "Attendance_Percentage",
        "Average_Marks", "Total_Marks", "Rank"
    ]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()

# Title
st.title("📊 Student Performance and Attendance Dashboard")
st.caption("Academic Performance Analysis | Python & Streamlit")

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

sections = ["All"] + sorted(df["Section"].dropna().unique().tolist())
selected_section = st.sidebar.selectbox("Select Section", sections)

grades = ["All"] + sorted(df["Grade"].dropna().unique().tolist())
selected_grade = st.sidebar.selectbox("Select Grade", grades)

search_name = st.sidebar.text_input("Search Student")

# Apply filters
filtered_df = df.copy()

if selected_section != "All":
    filtered_df = filtered_df[
        filtered_df["Section"] == selected_section
    ]

if selected_grade != "All":
    filtered_df = filtered_df[
        filtered_df["Grade"] == selected_grade
    ]

if search_name:
    filtered_df = filtered_df[
        filtered_df["Name"].str.contains(
            search_name, case=False, na=False
        )
    ]

# KPI calculations
total_students = len(filtered_df)
avg_marks = filtered_df["Average_Marks"].mean()
avg_attendance = filtered_df["Attendance_Percentage"].mean()

passed = (
    filtered_df["Result"].astype(str).str.strip().str.lower() == "pass"
).sum()

pass_percentage = (
    (passed / total_students) * 100 if total_students else 0
)

needs_support = (
    filtered_df["Needs_Support"].astype(str).str.strip().str.lower()
    .isin(["yes", "true", "1"])
).sum()

# KPI Cards
st.subheader("📌 Overall Performance")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Students", total_students)
c2.metric("Average Marks", f"{avg_marks:.2f}" if pd.notna(avg_marks) else "N/A")
c3.metric("Average Attendance", f"{avg_attendance:.2f}%" if pd.notna(avg_attendance) else "N/A")
c4.metric("Pass Percentage", f"{pass_percentage:.2f}%")
c5.metric("Needs Support", needs_support)

st.divider()

# Subject-wise performance
st.subheader("📚 Subject-wise Average Marks")

subject_columns = ["Python", "DBMS", "DSA"]

subject_data = filtered_df[subject_columns].mean().reset_index()
subject_data.columns = ["Subject", "Average Marks"]

fig1 = px.bar(
    subject_data,
    x="Subject",
    y="Average Marks",
    color="Subject",
    text_auto=".2f",
    title="Average Marks by Subject"
)

st.plotly_chart(fig1, use_container_width=True)

# Two-column charts
left, right = st.columns(2)

with left:
    st.subheader("🏆 Grade Distribution")

    grade_data = (
        filtered_df["Grade"]
        .value_counts()
        .reset_index()
    )
    grade_data.columns = ["Grade", "Students"]

    fig2 = px.pie(
        grade_data,
        names="Grade",
        values="Students",
        hole=0.45,
        title="Student Grade Distribution"
    )

    st.plotly_chart(fig2, use_container_width=True)

with right:
    st.subheader("🏫 Section Comparison")

    section_data = (
        filtered_df.groupby("Section", as_index=False)
        .agg(
            Average_Marks=("Average_Marks", "mean"),
            Average_Attendance=("Attendance_Percentage", "mean")
        )
    )

    fig3 = px.bar(
        section_data,
        x="Section",
        y="Average_Marks",
        color="Section",
        text_auto=".2f",
        title="Average Marks by Section"
    )

    st.plotly_chart(fig3, use_container_width=True)

# Attendance vs marks
st.divider()
st.subheader("📈 Attendance vs Academic Performance")

fig4 = px.scatter(
    filtered_df,
    x="Attendance_Percentage",
    y="Average_Marks",
    color="Section",
    hover_name="Name",
    size="Total_Marks",
    title="Attendance vs Average Marks"
)

fig4.add_vline(
    x=75,
    line_dash="dash",
    annotation_text="75% Attendance"
)

st.plotly_chart(fig4, use_container_width=True)

# Student performance table
st.divider()
st.subheader("👩‍🎓 Student Performance Details")

display_columns = [
    "Student_ID", "Name", "Section",
    "Python", "DBMS", "DSA",
    "Attendance_Percentage",
    "Average_Marks", "Grade", "Result"
]

st.dataframe(
    filtered_df[display_columns].sort_values(
        "Average_Marks", ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

# Students requiring support
st.divider()
st.subheader("⚠️ Students Requiring Attention")

support_df = filtered_df[
    filtered_df["Needs_Support"].astype(str).str.strip().str.lower()
    .isin(["yes", "true", "1"])
]

if not support_df.empty:
    st.dataframe(support_df, use_container_width=True, hide_index=True)
else:
    st.success("No students currently require additional support.")

st.caption("Student Performance and Attendance Dashboard | Developed using Python")
