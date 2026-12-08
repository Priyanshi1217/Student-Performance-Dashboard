-- ============================================================================
-- File        : insert_data.sql
-- Project     : Student Performance and Attendance Dashboard (PS12)
-- Description : Inserts the student, marks, and attendance records matching
--               Data/students.csv, Data/marks.csv, and Data/attendance.csv.
-- ============================================================================

-- 1. Insert student details
INSERT INTO students (student_id, name, section) VALUES ('S001', 'Aarav', 'A');
INSERT INTO students (student_id, name, section) VALUES ('S002', 'Ananya', 'A');
INSERT INTO students (student_id, name, section) VALUES ('S003', 'Rohan', 'B');
INSERT INTO students (student_id, name, section) VALUES ('S004', 'Meera', 'B');
INSERT INTO students (student_id, name, section) VALUES ('S005', 'Kabir', 'A');
INSERT INTO students (student_id, name, section) VALUES ('S006', 'Isha', 'B');
INSERT INTO students (student_id, name, section) VALUES ('S007', 'Arjun', 'A');
INSERT INTO students (student_id, name, section) VALUES ('S008', 'Diya', 'B');
INSERT INTO students (student_id, name, section) VALUES ('S009', 'Vihaan', 'A');
INSERT INTO students (student_id, name, section) VALUES ('S010', 'Myra', 'B');

-- 2. Insert subject marks (grade and result_status are populated by grade_procedure.sql)
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S001', 85, 78, 90);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S002', 92, 88, 95);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S003', 67, 72, 70);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S004', 76, 81, 79);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S005', 58, 65, 62);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S006', 89, 91, 87);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S007', 73, 69, 75);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S008', 95, 93, 97);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S009', 64, 70, 68);
INSERT INTO marks (student_id, python_marks, dbms_marks, dsa_marks) VALUES ('S010', 81, 85, 83);

-- 3. Insert attendance records
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S001', 85, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S002', 88, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S003', 70, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S004', 80, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S005', 65, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S006', 89, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S007', 72, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S008', 90, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S009', 68, 90);
INSERT INTO attendance (student_id, classes_attended, total_classes) VALUES ('S010', 84, 90);

COMMIT;
