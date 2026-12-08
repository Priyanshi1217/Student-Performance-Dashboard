# Student Performance and Attendance Dashboard (PS12)

A data analytics project combining **Python (Pandas, Matplotlib, Seaborn)**, **Oracle SQL / PL/SQL**, and **Power BI** to analyze student academic marks and attendance records, check data quality, and identify students who may need academic or attendance support.

---

## Problem Statement

Colleges often maintain student profiles, subject marks, and attendance logs across separate files or spreadsheets. Without combining and validating these records, it is difficult for faculty to spot early warning signs—such as falling attendance or declining subject scores—and take timely action.

## Objectives

- Combine student details, subject marks (`Python`, `DBMS`, `DSA`), and attendance data into a single validated dataset.
- Detect and transparently handle missing values, duplicate IDs, and out-of-range marks or attendance entries without silently dropping records.
- Calculate attendance percentages, total/average marks, grades, pass/fail status, student ranks, and support flags.
- Implement normalized Oracle database tables, analytical views, SQL queries, and a PL/SQL grading procedure.
- Present clear KPIs, charts, and an interactive Power BI dashboard blueprint for academic review.

---

## Technologies Used

- **Python 3.14:** `pandas`, `numpy`, `matplotlib`, `seaborn`
- **Database:** Oracle SQL & PL/SQL (Oracle 12c+ compatible; scripts prepared for Oracle SQL Developer)
- **BI & Visualization:** Power BI Desktop (build guide ready; `.pbix` pending software installation) & Python EDA charts
- **Version Control & Docs:** Git, GitHub, Markdown

---

## Project Folder Structure

```text
Student-Performance-Dashboard/
│
├── Data/
│   ├── students.csv
│   ├── marks.csv
│   ├── attendance.csv
│   └── cleaned_student_data.csv
│
├── Python/
│   ├── test_setup.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   └── visualizations.py
│
├── SQL/
│   ├── create_tables.sql
│   ├── insert_data.sql
│   ├── analysis_queries.sql
│   └── grade_procedure.sql
│
├── PowerBi/
│   └── README_PowerBI_Guide.md        # Step-by-step guide (dashboard.pbix pending)
│
├── Reports/
│   ├── charts/                        # Generated Python PNG charts
│   ├── data_quality_report.md
│   └── analysis_report.md
│
├── Screenshots/
│   └── .gitkeep                       # Reserved for Power BI dashboard screenshots
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Setup & Installation Instructions

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd Student-Performance-Dashboard
   ```
2. **Create and activate a virtual environment (Windows PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. **Install required Python libraries:**
   ```powershell
   pip install -r requirements.txt
   ```
4. **Verify environment setup:**
   ```powershell
   python Python/test_setup.py
   ```

---

## How to Run the Python Scripts

Run the scripts in order from the project root directory (with `.venv` activated):

```powershell
# 1. Clean, validate, merge datasets, and generate Data/cleaned_student_data.csv
python Python/data_cleaning.py

# 2. Compute summary statistics, KPIs, rankings, and at-risk insights
python Python/data_analysis.py

# 3. Generate analysis charts into Reports/charts/
python Python/visualizations.py
```

---

## How to Execute the Oracle SQL & PL/SQL Scripts

> **Note:** Oracle Database / SQL Developer setup is still in progress on the development machine, so these scripts have been written and reviewed for Oracle 12c+ syntax but not yet executed against a live Oracle instance.

Once connected to an Oracle schema in **Oracle SQL Developer**, run each file using **Run Script (`F5`)** in the following order:

1. `SQL/create_tables.sql` — Creates `students`, `marks`, and `attendance` tables with primary keys, foreign keys, and `CHECK` constraints.
2. `SQL/insert_data.sql` — Inserts the 10 sample student records matching the CSV files and commits changes.
3. `SQL/grade_procedure.sql` — Enables `SERVEROUTPUT` (also open **View → Dbms Output**), compiles `assign_student_grade` and `update_all_grades`, runs the test block (including `S999` exception handling), and populates grades.
4. `SQL/analysis_queries.sql` — Creates `vw_student_performance` and `vw_students_needing_support` views and executes analytical queries (`JOIN`, `GROUP BY`, `HAVING`, subqueries, `RANK()`).

---

## Power BI Dashboard

> **Status:** `PowerBi/dashboard.pbix` is pending because Power BI Desktop is not yet installed.

A complete beginner-friendly guide is available in [`PowerBi/README_PowerBI_Guide.md`](PowerBi/README_PowerBI_Guide.md). It includes:
- Importing `Data/cleaned_student_data.csv` and unpivoting subject columns (`Subject_Marks`) for a working **Subject** slicer.
- DAX measures (`Total Students`, `Average Marks`, `Average Attendance (%)`, `Pass Percentage`, `Students Requiring Attention`, `Subject Avg Marks`).
- Visual layout for KPI cards, subject averages, student comparison, grade/attendance distributions, scatter plot (attendance vs. marks), and slicers (`Section`, `Subject`, `Grade`).

---

## Key Findings (From Current 10-Student Dataset)

- **Overall KPIs:** `10` students | `79.27` average marks | `87.89%` average attendance | `100.00%` pass rate | `1` student flagged as needing support.
- **Subject Averages:** DSA led at `80.60`, followed by DBMS (`79.20`) and Python (`78.00`).
- **Section Comparison:** Section B averaged `83.07` marks (`91.78%` attendance), compared to Section A at `75.47` marks (`84.00%` attendance).
- **Top Performers:** Diya (`S008`, `95.00`, Rank 1), Ananya (`S002`, `91.67`, Rank 2), and Isha (`S006`, `89.00`, Rank 3).
- **Attention Required:** Kabir (`S005`) had `72.22%` attendance (below the `75%` requirement) and `61.67` average marks. Vihaan (`S009`, `75.56%` attendance) and Rohan (`S003`, `77.78%` attendance) are borderline.
- **Attendance–Marks Relationship:** Observed Pearson correlation is `0.9859` across the 10 records, showing a strong positive association in this sample (noting that correlation alone does not establish direct causation).

Full details are documented in [`Reports/data_quality_report.md`](Reports/data_quality_report.md) and [`Reports/analysis_report.md`](Reports/analysis_report.md).

---

## Screenshots

- **Power BI Dashboard Screenshots:** Will be added to `Screenshots/` once `PowerBi/dashboard.pbix` is built in Power BI Desktop.
- **Python EDA Charts:** Currently available in `Reports/charts/`:
  - `Reports/charts/subject_average_marks.png`
  - `Reports/charts/student_performance_comparison.png`
  - `Reports/charts/grade_distribution.png`
  - `Reports/charts/attendance_vs_marks.png`
  - `Reports/charts/section_comparison.png`

---

## Future Scope

- Expand the dataset to multi-semester records (20–100+ students) and multiple academic terms.
- Automate CSV ingestion directly into Oracle Database using Python (`oracledb`) or SQL*Loader.
- Complete and publish the interactive `PowerBi/dashboard.pbix` report with drill-through student profiles.
- Add automated email/alert notifications for students falling below the 75% attendance threshold.
