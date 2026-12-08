# Student Performance and Attendance Analysis Report

**Project:** Student Performance and Attendance Dashboard (PS12)  
**Source Script:** [`Python/data_analysis.py`](../Python/data_analysis.py)  
**Visualizations:** [`Python/visualizations.py`](../Python/visualizations.py) (`Reports/charts/`)  
**Dataset:** [`Data/cleaned_student_data.csv`](../Data/cleaned_student_data.csv) (`N = 10` students)

---

## 1. Executive Summary (Key KPIs)

| Metric | Value |
|---|---:|
| Total Students | 10 |
| Overall Average Marks | 79.27 / 100 |
| Overall Average Attendance | 87.89% |
| Pass Percentage | 100.00% (10 Passed, 0 Failed) |
| Students Requiring Attention | 1 (10.0%) |

---

## 2. Subject-Wise Performance

| Subject | Mean | Median | Min | Max | Std. Dev. |
|---|---:|---:|---:|---:|---:|
| **DSA** | 80.60 | 81.0 | 62.0 | 97.0 | 11.84 |
| **DBMS** | 79.20 | 79.5 | 65.0 | 93.0 | 9.93 |
| **Python** | 78.00 | 78.5 | 58.0 | 95.0 | 12.52 |

**Observations:**
- **DSA** has the highest class average (`80.60`) and the single highest subject score (`97` by Diya, `S008`).
- **Python** has the lowest mean (`78.00`) and widest spread (`std = 12.52`), ranging from `58` (`S005`) to `95` (`S008`).
- **DBMS** shows the most consistent performance across students (`std = 9.93`).

*(Chart: `Reports/charts/subject_average_marks.png`)*

---

## 3. Section-Wise Comparison

| Section | Students | Avg. Marks | Avg. Attendance | Min Avg. Marks | Max Avg. Marks |
|---|---:|---:|---:|---:|---:|
| **Section A** | 5 | 75.47 | 84.00% | 61.67 | 91.67 |
| **Section B** | 5 | 83.07 | 91.78% | 69.67 | 95.00 |

**Observations:**
- Both sections have equal size (`5` students each).
- **Section B** outperforms **Section A** by `7.60` average marks (`83.07` vs. `75.47`) and has `7.78` percentage points higher average attendance (`91.78%` vs. `84.00%`).

*(Chart: `Reports/charts/section_comparison.png`)*

---

## 4. Grade & Attendance Distribution

### Grade Distribution
- **A+ (`>= 90%`)**: 2 students (`20.0%`) — Diya (`95.00`), Ananya (`91.67`)
- **A (`80%–89.99%`)**: 3 students (`30.0%`) — Isha (`89.00`), Aarav (`84.33`), Myra (`83.00`)
- **B (`70%–79.99%`)**: 2 students (`20.0%`) — Meera (`78.67`), Arjun (`72.33`)
- **C (`60%–69.99%`)**: 3 students (`30.0%`) — Rohan (`69.67`), Vihaan (`67.33`), Kabir (`61.67`)
- **D / F (`< 60%`)**: 0 students (`0.0%`)

Half of the batch (`50%`) achieved Grade `A` or `A+`.

### Attendance Distribution
- **Excellent (`>= 90%`)**: 5 students (`50.0%`)
- **Satisfactory (`75%–89.99%`)**: 4 students (`40.0%`)
- **Low (`< 75%`)**: 1 student (`10.0%`)

*(Chart: `Reports/charts/grade_distribution.png`)*

---

## 5. Top Performers & Students Requiring Attention

### Top 3 Performing Students
| Rank | Student_ID | Name | Section | Total Marks | Average Marks | Attendance % | Grade |
|---:|---|---|---|---:|---:|---:|---|
| 1 | S008 | Diya | B | 285 | 95.00 | 100.00% | A+ |
| 2 | S002 | Ananya | A | 275 | 91.67 | 97.78% | A+ |
| 3 | S006 | Isha | B | 267 | 89.00 | 98.89% | A |

### Students Requiring Attention (`Attendance < 75%` or `Avg Marks < 60%`)
| Student_ID | Name | Section | Average Marks | Attendance % | Grade | Attendance Status |
|---|---|---|---:|---:|---|---|
| **S005** | **Kabir** | A | 61.67 | 72.22% | C | Low |

- **Kabir (`S005`)** is the only student below the 75% attendance threshold (`72.22%`, `65/90` classes attended) and also holds the lowest average marks (`61.67`, Python `58`).

### Borderline Watchlist (`Average Marks < 70%` or `Attendance < 80%`)
- **Vihaan (`S009`, Section A):** `67.33` average marks, `75.56%` attendance (just `0.56%` above the 75% cutoff).
- **Rohan (`S003`, Section B):** `69.67` average marks, `77.78%` attendance.

*(Chart: `Reports/charts/student_performance_comparison.png`)*

---

## 6. Relationship Between Attendance and Marks

- **Pearson Correlation Coefficient (`r`):** **`0.9859`**

In this 10-student dataset, students with higher attendance consistently scored higher average marks (for example, all 5 students with `>= 90%` attendance scored above `83`, while the 3 students below `78%` attendance scored below `70`).

> **Analytical Caveat (Correlation vs. Causation):**  
> Although `r = 0.9859` indicates a very strong positive linear association in this sample, **correlation does not prove direct causation**. Higher attendance does not automatically cause higher marks on its own; shared underlying factors—such as regular study habits, interest in coursework, or personal circumstances—can drive both class attendance and exam performance, and the current sample size is small (`N = 10`).

*(Chart: `Reports/charts/attendance_vs_marks.png`)*

---

## 7. Actionable Recommendations

1. **Immediate Attendance Counseling for `S005` (Kabir):** Address attendance (`72.22%`) and provide targeted support in **Python** (`58`).
2. **Proactive Check-ins for Borderline Students:** Monitor `S009` (Vihaan, `75.56%` attendance) and `S003` (Rohan, `77.78%` attendance) before attendance drops below 75%.
3. **Section A Peer Mentoring:** Pair struggling students in Section A (`avg 75.47`) with top performers (`S002` Ananya) or conduct short Python revision sessions.
