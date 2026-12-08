# Data Quality Report

**Project:** Student Performance and Attendance Dashboard (PS12)  
**Source Script:** [`Python/data_cleaning.py`](../Python/data_cleaning.py)  
**Cleaned Output:** [`Data/cleaned_student_data.csv`](../Data/cleaned_student_data.csv)  

---

## 1. Datasets Processed

Three raw CSV datasets were loaded and merged on `Student_ID`:

| Dataset | Records | Columns | Key Identifier |
|---|---:|---|---|
| `Data/students.csv` | 10 | `Student_ID`, `Name`, `Section` | `Student_ID` |
| `Data/marks.csv` | 10 | `Student_ID`, `Python`, `DBMS`, `DSA` | `Student_ID` |
| `Data/attendance.csv` | 10 | `Student_ID`, `Classes_Attended`, `Total_Classes` | `Student_ID` |
| **Merged Output (`cleaned_student_data.csv`)** | **10** | **17** (14 core + 3 quality/support flags) | `Student_ID` |

---

## 2. Data Quality & Validation Results

All validation checks were executed programmatically via `.venv\Scripts\python.exe Python/data_cleaning.py`:

| Check Category | Table / Columns Checked | Result Observed | Status |
|---|---|---:|---|
| Missing values (raw tables) | `students`, `marks`, `attendance` | 0 missing cells | Passed |
| Duplicate `Student_ID` records | `students`, `marks`, `attendance` | 0 duplicate IDs | Passed |
| Cross-file ID consistency | `Student_ID` across all 3 CSVs | 0 unmatched IDs | Passed |
| Missing values after outer merge | All 8 merged source columns | 0 missing values | Passed |
| Invalid Python marks (`< 0` or `> 100`) | `Python` | 0 invalid records | Passed |
| Invalid DBMS marks (`< 0` or `> 100`) | `DBMS` | 0 invalid records | Passed |
| Invalid DSA marks (`< 0` or `> 100`) | `DSA` | 0 invalid records | Passed |
| Invalid attendance (`< 0`, `Total <= 0`, or `Attended > Total`) | `Classes_Attended`, `Total_Classes` | 0 invalid records | Passed |

---

## 3. Issues Identified and How They Were Handled

Although the current 10-student dataset had zero missing, duplicate, or out-of-range values, the initial pipeline had structural gaps that were identified and resolved in [`Python/data_cleaning.py`](../Python/data_cleaning.py):

1. **Risk of Silent Record Loss on Merge:**  
   - *Previous behavior:* Used an inner merge (`pd.merge(..., on="Student_ID")`), which would silently drop any student missing from `marks.csv` or `attendance.csv`.  
   - *Fix applied:* Added explicit cross-file ID consistency checks and switched to an **outer merge (`how="outer"`)** so incomplete records are preserved and flagged instead of silently deleted.

2. **Formatting & Whitespace Consistency:**  
   - *Fix applied:* Stripped leading/trailing whitespace from `Student_ID`, `Name`, and `Section`, and normalized `Section` values to uppercase (`A`, `B`).

3. **Floating-Point Precision in Derived Percentages:**  
   - *Previous behavior:* `Attendance_Percentage` and `Average_Marks` were exported with long unrounded decimals (for example, `94.44444444444444`).  
   - *Fix applied:* Rounded both metrics to **2 decimal places** for cleaner reporting and Power BI display.

4. **Transparent Record-Level Quality & Support Flagging:**  
   - *Fix applied:* Added `Data_Quality_Flag` (all 10 current records marked `Clean`), `Attendance_Status` (`Low` if `< 75%`, else `Good`), and `Needs_Support` (`Yes` if attendance `< 75%`, average marks `< 60%`, or `Result == "Fail"`).
   - *Result validation:* `Determine Result` checks both `Average_Marks >= 40` and all individual subjects `>= 40`, preventing a student who failed a single subject from being marked `Pass`.

---

## 4. Scalability Readiness

The cleaning pipeline does not hardcode student counts or section names. As new student records (20, 50, or more) are added to the three source CSVs, `data_cleaning.py` will automatically detect duplicates, preserve unmatched IDs, flag invalid marks/attendance without deleting rows, and recompute ranks, grades, and support flags.
