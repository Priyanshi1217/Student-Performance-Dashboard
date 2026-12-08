-- ============================================================================
-- File        : analysis_queries.sql
-- Project     : Student Performance and Attendance Dashboard (PS12)
-- Description : Analytical views and queries using JOIN, GROUP BY, HAVING,
--               ORDER BY, aggregate functions, and subqueries.
-- ============================================================================

-- 1. Analytical View: Complete Student Performance & Attendance Summary
CREATE OR REPLACE VIEW vw_student_performance AS
SELECT
    s.student_id,
    s.name,
    s.section,
    m.python_marks,
    m.dbms_marks,
    m.dsa_marks,
    a.classes_attended,
    a.total_classes,
    ROUND((a.classes_attended / a.total_classes) * 100, 2) AS attendance_percentage,
    (m.python_marks + m.dbms_marks + m.dsa_marks) AS total_marks,
    ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) AS average_marks,
    CASE
        WHEN ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) >= 90 THEN 'A+'
        WHEN ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) >= 80 THEN 'A'
        WHEN ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) >= 70 THEN 'B'
        WHEN ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) >= 60 THEN 'C'
        WHEN ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) >= 40 THEN 'D'
        ELSE 'F'
    END AS grade,
    CASE
        WHEN ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) >= 40
         AND m.python_marks >= 40
         AND m.dbms_marks >= 40
         AND m.dsa_marks >= 40
        THEN 'Pass'
        ELSE 'Fail'
    END AS result_status,
    RANK() OVER (
        ORDER BY (m.python_marks + m.dbms_marks + m.dsa_marks) DESC
    ) AS student_rank,
    CASE
        WHEN ROUND((a.classes_attended / a.total_classes) * 100, 2) < 75 THEN 'Low'
        ELSE 'Good'
    END AS attendance_status,
    CASE
        WHEN ROUND((a.classes_attended / a.total_classes) * 100, 2) < 75
          OR ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) < 60
          OR m.python_marks < 40
          OR m.dbms_marks < 40
          OR m.dsa_marks < 40
        THEN 'Yes'
        ELSE 'No'
    END AS needs_support
FROM students s
JOIN marks m ON s.student_id = m.student_id
JOIN attendance a ON s.student_id = a.student_id;

-- 2. Analytical View: Students Requiring Academic or Attendance Support
CREATE OR REPLACE VIEW vw_students_needing_support AS
SELECT
    student_id,
    name,
    section,
    average_marks,
    attendance_percentage,
    grade,
    result_status,
    attendance_status
FROM vw_student_performance
WHERE needs_support = 'Yes';

-- ============================================================================
-- Analytical Queries
-- ============================================================================

-- Query A: Overall KPI Summary
SELECT
    COUNT(*) AS total_students,
    ROUND(AVG(average_marks), 2) AS overall_avg_marks,
    ROUND(AVG(attendance_percentage), 2) AS overall_avg_attendance,
    ROUND(
        (SUM(CASE WHEN result_status = 'Pass' THEN 1 ELSE 0 END) / COUNT(*)) * 100,
        2
    ) AS pass_percentage,
    SUM(CASE WHEN needs_support = 'Yes' THEN 1 ELSE 0 END) AS students_needing_support
FROM vw_student_performance;

-- Query B: Ranked Student Scorecard
SELECT
    student_rank,
    student_id,
    name,
    section,
    total_marks,
    average_marks,
    attendance_percentage,
    grade,
    result_status,
    needs_support
FROM vw_student_performance
ORDER BY student_rank, student_id;

-- Query C: Subject-wise Average, Minimum, and Maximum Marks
SELECT 'Python' AS subject, ROUND(AVG(python_marks), 2) AS avg_marks, MIN(python_marks) AS min_marks, MAX(python_marks) AS max_marks FROM marks
UNION ALL
SELECT 'DBMS'   AS subject, ROUND(AVG(dbms_marks), 2)   AS avg_marks, MIN(dbms_marks)   AS min_marks, MAX(dbms_marks)   AS max_marks FROM marks
UNION ALL
SELECT 'DSA'    AS subject, ROUND(AVG(dsa_marks), 2)    AS avg_marks, MIN(dsa_marks)    AS min_marks, MAX(dsa_marks)    AS max_marks FROM marks;

-- Query D: Section-wise Performance & Attendance Summary (JOIN + GROUP BY)
SELECT
    s.section,
    COUNT(s.student_id) AS total_students,
    ROUND(AVG((m.python_marks + m.dbms_marks + m.dsa_marks) / 3), 2) AS avg_marks,
    ROUND(AVG((a.classes_attended / a.total_classes) * 100), 2) AS avg_attendance_pct
FROM students s
JOIN marks m ON s.student_id = m.student_id
JOIN attendance a ON s.student_id = a.student_id
GROUP BY s.section
ORDER BY avg_marks DESC;

-- Query E: Sections with High Average Marks (>= 80) using GROUP BY and HAVING
SELECT
    s.section,
    COUNT(*) AS student_count,
    ROUND(AVG((m.python_marks + m.dbms_marks + m.dsa_marks) / 3), 2) AS section_avg_marks
FROM students s
JOIN marks m ON s.student_id = m.student_id
GROUP BY s.section
HAVING AVG((m.python_marks + m.dbms_marks + m.dsa_marks) / 3) >= 80
ORDER BY section_avg_marks DESC;

-- Query F: Grade Distribution
SELECT
    grade,
    COUNT(*) AS student_count,
    ROUND((COUNT(*) / SUM(COUNT(*)) OVER ()) * 100, 2) AS percentage_of_class
FROM vw_student_performance
GROUP BY grade
ORDER BY grade;

-- Query G: Top 3 Performing Students
SELECT
    student_rank,
    student_id,
    name,
    section,
    total_marks,
    average_marks,
    attendance_percentage,
    grade
FROM vw_student_performance
ORDER BY student_rank, student_id
FETCH FIRST 3 ROWS ONLY;

-- Query H: Students Scoring Above Class Average (Subquery)
SELECT
    s.student_id,
    s.name,
    s.section,
    ROUND((m.python_marks + m.dbms_marks + m.dsa_marks) / 3, 2) AS average_marks
FROM students s
JOIN marks m ON s.student_id = m.student_id
WHERE (m.python_marks + m.dbms_marks + m.dsa_marks) / 3 > (
    SELECT AVG((python_marks + dbms_marks + dsa_marks) / 3)
    FROM marks
)
ORDER BY average_marks DESC;

-- Query I: Top Scorer in Each Section (Correlated Subquery)
SELECT
    v1.section,
    v1.student_id,
    v1.name,
    v1.total_marks,
    v1.average_marks
FROM vw_student_performance v1
WHERE v1.total_marks = (
    SELECT MAX(v2.total_marks)
    FROM vw_student_performance v2
    WHERE v2.section = v1.section
)
ORDER BY v1.section;
