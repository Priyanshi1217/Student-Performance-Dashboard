from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
data_path = base_dir / "Data" / "cleaned_student_data.csv"

df = pd.read_csv(data_path)
subjects = ["Python", "DBMS", "DSA"]

print("==========================================")
print("   STUDENT PERFORMANCE & ATTENDANCE EDA   ")
print("==========================================")

# 1. Overall KPIs
total_students = len(df)
overall_avg_marks = df["Average_Marks"].mean()
overall_avg_attendance = df["Attendance_Percentage"].mean()
pass_percentage = (df["Result"] == "Pass").mean() * 100
support_count = int((df["Needs_Support"] == "Yes").sum())

print("\n1. Overall KPIs")
print(f"Total Students               : {total_students}")
print(f"Overall Average Marks        : {overall_avg_marks:.2f}")
print(f"Overall Average Attendance   : {overall_avg_attendance:.2f}%")
print(f"Pass Percentage              : {pass_percentage:.2f}%")
print(f"Students Requiring Attention : {support_count}")

# 2. Subject-wise Summary Statistics
print("\n2. Subject-wise Summary Statistics")
subject_stats = df[subjects].agg(["mean", "median", "min", "max", "std"]).T.round(2)
print(subject_stats)

# 3. Section-wise Performance Comparison
print("\n3. Section-wise Comparison")
section_summary = df.groupby("Section").agg(
    Students=("Student_ID", "count"),
    Avg_Marks=("Average_Marks", "mean"),
    Avg_Attendance=("Attendance_Percentage", "mean"),
    Min_Marks=("Average_Marks", "min"),
    Max_Marks=("Average_Marks", "max"),
).round(2)
print(section_summary)

# 4. Grade Distribution
print("\n4. Grade Distribution")
grade_counts = df["Grade"].value_counts().sort_index()
for grade, count in grade_counts.items():
    pct = (count / total_students) * 100
    print(f"Grade {grade:<2} : {count} student(s) ({pct:.1f}%)")

# 5. Attendance Distribution Buckets
print("\n5. Attendance Distribution")
def attendance_band(pct):
    if pd.isna(pct):
        return "Invalid/Missing"
    if pct >= 90:
        return "Excellent (>= 90%)"
    elif pct >= 75:
        return "Satisfactory (75% - 89.99%)"
    else:
        return "Low (< 75%)"

df["Attendance_Band"] = df["Attendance_Percentage"].apply(attendance_band)
print(df["Attendance_Band"].value_counts())

# 6. Top Performing Students
print("\n6. Top 3 Performing Students")
top_students = df.sort_values(by=["Rank", "Student_ID"]).head(3)
print(top_students[["Rank", "Student_ID", "Name", "Section", "Total_Marks", "Average_Marks", "Attendance_Percentage", "Grade"]].to_string(index=False))

# 7. Students with Low Attendance (< 75%) or Low Marks (< 60% / Grade C borderline)
print("\n7. Students Requiring Attention (Attendance < 75% or Avg Marks < 60%)")
attention_students = df[df["Needs_Support"] == "Yes"]
if attention_students.empty:
    print("None")
else:
    print(attention_students[["Student_ID", "Name", "Section", "Average_Marks", "Attendance_Percentage", "Grade", "Attendance_Status"]].to_string(index=False))

print("\n8. Borderline Students (Average Marks < 70% or Attendance < 80%)")
borderline = df[(df["Average_Marks"] < 70) | (df["Attendance_Percentage"] < 80)].sort_values("Average_Marks")
if borderline.empty:
    print("None")
else:
    print(borderline[["Student_ID", "Name", "Section", "Average_Marks", "Attendance_Percentage", "Grade"]].to_string(index=False))

# 9. Correlation between Attendance and Marks
correlation = df["Attendance_Percentage"].corr(df["Average_Marks"])
print(f"\n9. Correlation (Attendance % vs Average Marks): {correlation:.4f}")
