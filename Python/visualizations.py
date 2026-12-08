from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

base_dir = Path(__file__).resolve().parent.parent
data_path = base_dir / "Data" / "cleaned_student_data.csv"
charts_dir = base_dir / "Reports" / "charts"
charts_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(data_path)
subjects = ["Python", "DBMS", "DSA"]

sns.set_theme(style="whitegrid")
PRIMARY_COLOR = "#1F4E79"
SECONDARY_COLOR = "#2E86AB"
ALERT_COLOR = "#C73E1D"

# 1. Subject-wise Average Marks
subject_avgs = df[subjects].mean().sort_values(ascending=False)
plt.figure(figsize=(7, 4.5))
bars = plt.bar(subject_avgs.index, subject_avgs.values, color=[PRIMARY_COLOR, SECONDARY_COLOR, "#4A90E2"], width=0.5)
plt.title("Subject-wise Average Marks", fontsize=13, fontweight="bold", pad=12)
plt.ylabel("Average Marks (out of 100)")
plt.ylim(0, 100)
for bar in bars:
    val = bar.get_height()
    plt.text(bar.get_x() + bar.get_width() / 2, val + 1.5, f"{val:.2f}", ha="center", fontsize=10, fontweight="bold")
plt.tight_layout()
plt.savefig(charts_dir / "subject_average_marks.png", dpi=150)
plt.close()

# 2. Student Performance Comparison (sorted by Average Marks)
df_sorted = df.sort_values("Average_Marks", ascending=True)
colors = [ALERT_COLOR if need == "Yes" else PRIMARY_COLOR for need in df_sorted["Needs_Support"]]

plt.figure(figsize=(8.5, 5))
bars = plt.barh(df_sorted["Name"] + " (" + df_sorted["Student_ID"] + ")", df_sorted["Average_Marks"], color=colors)
plt.title("Student Average Marks Comparison (Red = Needs Attention)", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Average Marks")
plt.xlim(0, 105)
for bar in bars:
    val = bar.get_width()
    plt.text(val + 1, bar.get_y() + bar.get_height() / 2, f"{val:.2f}", va="center", fontsize=9)
plt.tight_layout()
plt.savefig(charts_dir / "student_performance_comparison.png", dpi=150)
plt.close()

# 3. Grade Distribution
grade_order = [g for g in ["A+", "A", "B", "C", "D", "F"] if g in df["Grade"].values]
grade_counts = df["Grade"].value_counts().reindex(grade_order)

plt.figure(figsize=(7, 4.5))
bars = plt.bar(grade_counts.index, grade_counts.values, color=SECONDARY_COLOR, width=0.5)
plt.title("Grade Distribution", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Grade")
plt.ylabel("Number of Students")
plt.yticks(range(0, int(grade_counts.max()) + 2))
for bar in bars:
    val = int(bar.get_height())
    plt.text(bar.get_x() + bar.get_width() / 2, val + 0.1, str(val), ha="center", fontsize=10, fontweight="bold")
plt.tight_layout()
plt.savefig(charts_dir / "grade_distribution.png", dpi=150)
plt.close()

# 4. Attendance Percentage vs Average Marks
plt.figure(figsize=(7.5, 5))
sns.regplot(
    data=df,
    x="Attendance_Percentage",
    y="Average_Marks",
    scatter_kws={"s": 70, "color": PRIMARY_COLOR},
    line_kws={"color": SECONDARY_COLOR, "linewidth": 2},
    ci=None,
)
plt.axvline(75, color=ALERT_COLOR, linestyle="--", linewidth=1.5, label="75% Attendance Threshold")
for _, row in df.iterrows():
    plt.text(row["Attendance_Percentage"] + 0.4, row["Average_Marks"] + 0.5, row["Name"], fontsize=8.5)
plt.title("Attendance Percentage vs. Average Marks", fontsize=13, fontweight="bold", pad=12)
plt.xlabel("Attendance Percentage (%)")
plt.ylabel("Average Marks")
plt.legend()
plt.tight_layout()
plt.savefig(charts_dir / "attendance_vs_marks.png", dpi=150)
plt.close()

# 5. Section-wise Average Marks & Attendance
section_avg = df.groupby("Section")[["Average_Marks", "Attendance_Percentage"]].mean().reset_index()
section_melted = section_avg.melt(id_vars="Section", var_name="Metric", value_name="Score")
section_melted["Metric"] = section_melted["Metric"].replace({
    "Average_Marks": "Average Marks",
    "Attendance_Percentage": "Average Attendance (%)"
})

plt.figure(figsize=(7, 4.5))
ax = sns.barplot(data=section_melted, x="Section", y="Score", hue="Metric", palette=[PRIMARY_COLOR, SECONDARY_COLOR])
plt.title("Section-wise Average Marks and Attendance", fontsize=13, fontweight="bold", pad=12)
plt.ylabel("Percentage / Score")
plt.ylim(0, 105)
for container in ax.containers:
    ax.bar_label(container, fmt="%.2f", padding=3, fontsize=9)
plt.legend(title="")
plt.tight_layout()
plt.savefig(charts_dir / "section_comparison.png", dpi=150)
plt.close()

print(f"Charts generated successfully in {charts_dir}")
