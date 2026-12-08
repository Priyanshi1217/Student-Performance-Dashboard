from pathlib import Path
import pandas as pd

base_dir = Path(__file__).resolve().parent.parent
data_dir = base_dir / "Data"

students = pd.read_csv(data_dir / "students.csv")
marks = pd.read_csv(data_dir / "marks.csv")
attendance = pd.read_csv(data_dir / "attendance.csv")

print("--- Raw Dataset Overview ---")
print(f"students.csv rows   : {len(students)}")
print(f"marks.csv rows      : {len(marks)}")
print(f"attendance.csv rows : {len(attendance)}")

# Trim accidental whitespace in IDs and text columns
for df_part in [students, marks, attendance]:
    if "Student_ID" in df_part.columns:
        df_part["Student_ID"] = df_part["Student_ID"].astype(str).str.strip()

students["Name"] = students["Name"].astype(str).str.strip()
students["Section"] = students["Section"].astype(str).str.strip().str.upper()

# Check missing values and duplicates in each source table
print("\n--- Source Data Quality Checks ---")
for table_name, table_df in [("students", students), ("marks", marks), ("attendance", attendance)]:
    missing_count = int(table_df.isnull().sum().sum())
    dup_count = int(table_df["Student_ID"].duplicated().sum())
    print(f"{table_name}: missing_cells={missing_count}, duplicate_student_ids={dup_count}")

# Remove exact duplicate Student_ID rows while logging them transparently
students_dedup = students.drop_duplicates(subset=["Student_ID"], keep="first").copy()
marks_dedup = marks.drop_duplicates(subset=["Student_ID"], keep="first").copy()
attendance_dedup = attendance.drop_duplicates(subset=["Student_ID"], keep="first").copy()

# Check for unmatched Student_IDs before merging (use outer merge so no record is silently lost)
all_ids = set(students_dedup["Student_ID"]) | set(marks_dedup["Student_ID"]) | set(attendance_dedup["Student_ID"])
missing_in_marks = sorted(all_ids - set(marks_dedup["Student_ID"]))
missing_in_attendance = sorted(all_ids - set(attendance_dedup["Student_ID"]))
missing_in_students = sorted(all_ids - set(students_dedup["Student_ID"]))

print("\n--- Cross-File ID Consistency ---")
print("IDs missing in students.csv   :", missing_in_students if missing_in_students else "None")
print("IDs missing in marks.csv      :", missing_in_marks if missing_in_marks else "None")
print("IDs missing in attendance.csv :", missing_in_attendance if missing_in_attendance else "None")

df = pd.merge(students_dedup, marks_dedup, on="Student_ID", how="outer")
df = pd.merge(df, attendance_dedup, on="Student_ID", how="outer")

print("\nMissing Values After Merge:")
print(df.isnull().sum())

subjects = ["Python", "DBMS", "DSA"]

# Validate marks and attendance without deleting records
quality_flags = []
for idx, row in df.iterrows():
    issues = []

    if pd.isna(row.get("Name")) or str(row.get("Name")).strip() in ["", "nan"]:
        issues.append("Missing Name")
    if pd.isna(row.get("Section")) or str(row.get("Section")).strip() in ["", "nan"]:
        issues.append("Missing Section")

    for subject in subjects:
        val = row.get(subject)
        if pd.isna(val):
            issues.append(f"Missing {subject} marks")
        elif val < 0 or val > 100:
            issues.append(f"Invalid {subject} marks ({val})")
            df.at[idx, subject] = pd.NA

    attended = row.get("Classes_Attended")
    total_cls = row.get("Total_Classes")
    if pd.isna(attended) or pd.isna(total_cls):
        issues.append("Missing attendance data")
    elif total_cls <= 0 or attended < 0 or attended > total_cls:
        issues.append(f"Invalid attendance ({attended}/{total_cls})")

    quality_flags.append(", ".join(issues) if issues else "Clean")

df["Data_Quality_Flag"] = quality_flags

for subject in subjects:
    invalid_count = int(((df[subject] < 0) | (df[subject] > 100)).sum(skipna=True))
    print(f"Invalid {subject} marks: {invalid_count}")

invalid_attendance_mask = (
    df["Classes_Attended"].isna() |
    df["Total_Classes"].isna() |
    (df["Classes_Attended"] < 0) |
    (df["Total_Classes"] <= 0) |
    (df["Classes_Attended"] > df["Total_Classes"])
)
print("Invalid/Incomplete Attendance Records:", int(invalid_attendance_mask.sum()))

# Calculate Attendance Percentage safely
df["Attendance_Percentage"] = pd.NA
valid_att = ~invalid_attendance_mask
df.loc[valid_att, "Attendance_Percentage"] = (
    (df.loc[valid_att, "Classes_Attended"] / df.loc[valid_att, "Total_Classes"]) * 100
).round(2)

# Calculate Total and Average Marks
df["Total_Marks"] = df[subjects].sum(axis=1, min_count=1)
df["Average_Marks"] = df[subjects].mean(axis=1).round(2)

def calculate_grade(avg):
    if pd.isna(avg):
        return "Incomplete"
    if avg >= 90:
        return "A+"
    elif avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average_Marks"].apply(calculate_grade)

def determine_result(row):
    if row[subjects].isna().any():
        return "Incomplete"
    if row["Average_Marks"] >= 40 and (row[subjects] >= 40).all():
        return "Pass"
    return "Fail"

df["Result"] = df.apply(determine_result, axis=1)

df["Rank"] = df["Total_Marks"].rank(
    ascending=False, method="min"
).astype("Int64")

# Flag students with low attendance (< 75%) or low academic performance (< 60% or Fail)
def check_attendance_status(att):
    if pd.isna(att):
        return "Invalid"
    return "Low" if att < 75 else "Good"

df["Attendance_Status"] = df["Attendance_Percentage"].apply(check_attendance_status)

def check_support_needed(row):
    att = row["Attendance_Percentage"]
    avg = row["Average_Marks"]
    res = row["Result"]
    if (pd.notna(att) and att < 75) or (pd.notna(avg) and avg < 60) or res == "Fail":
        return "Yes"
    return "No"

df["Needs_Support"] = df.apply(check_support_needed, axis=1)

# Reorder columns cleanly, keeping original 14 columns first
ordered_columns = [
    "Student_ID", "Name", "Section",
    "Python", "DBMS", "DSA",
    "Classes_Attended", "Total_Classes", "Attendance_Percentage",
    "Total_Marks", "Average_Marks", "Grade", "Result", "Rank",
    "Attendance_Status", "Needs_Support", "Data_Quality_Flag"
]
df = df[ordered_columns].sort_values("Student_ID").reset_index(drop=True)

pass_percentage = (df["Result"] == "Pass").mean() * 100
average_performance = df["Average_Marks"].mean()
average_attendance = df["Attendance_Percentage"].mean()

print("\n--- Summary Metrics ---")
print("Total Students       :", len(df))
print("Pass Percentage      :", round(pass_percentage, 2), "%")
print("Average Marks        :", round(average_performance, 2))
print("Average Attendance   :", round(average_attendance, 2), "%")
print("Total Passed         :", int((df["Result"] == "Pass").sum()))
print("Total Failed         :", int((df["Result"] == "Fail").sum()))
print("Students Needing Help:", int((df["Needs_Support"] == "Yes").sum()))

print("\nFinal Cleaned Student Data:")
print(df.to_string(index=False))

output_path = data_dir / "cleaned_student_data.csv"
df.to_csv(output_path, index=False)

print(f"\nData cleaning completed successfully! Saved to {output_path}")

