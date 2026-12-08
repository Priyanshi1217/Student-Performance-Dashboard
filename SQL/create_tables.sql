-- ============================================================================
-- File        : create_tables.sql
-- Project     : Student Performance and Attendance Dashboard (PS12)
-- Description : Creates core normalized tables with primary keys, foreign keys,
--               and check constraints for Oracle Database (12c+).
-- ============================================================================

-- Uncomment the lines below only if you want to drop and recreate existing tables:
-- DROP TABLE attendance CASCADE CONSTRAINTS;
-- DROP TABLE marks CASCADE CONSTRAINTS;
-- DROP TABLE students CASCADE CONSTRAINTS;

CREATE TABLE students (
    student_id VARCHAR2(10) PRIMARY KEY,
    name       VARCHAR2(50) NOT NULL,
    section    CHAR(1)      NOT NULL,
    CONSTRAINT chk_student_section CHECK (section IN ('A', 'B', 'C', 'D'))
);

CREATE TABLE marks (
    student_id    VARCHAR2(10) PRIMARY KEY,
    python_marks  NUMBER(5, 2) NOT NULL,
    dbms_marks    NUMBER(5, 2) NOT NULL,
    dsa_marks     NUMBER(5, 2) NOT NULL,
    grade         VARCHAR2(15),
    result_status VARCHAR2(15),
    CONSTRAINT fk_marks_student FOREIGN KEY (student_id)
        REFERENCES students (student_id) ON DELETE CASCADE,
    CONSTRAINT chk_python_marks CHECK (python_marks BETWEEN 0 AND 100),
    CONSTRAINT chk_dbms_marks   CHECK (dbms_marks BETWEEN 0 AND 100),
    CONSTRAINT chk_dsa_marks    CHECK (dsa_marks BETWEEN 0 AND 100)
);

CREATE TABLE attendance (
    student_id       VARCHAR2(10) PRIMARY KEY,
    classes_attended NUMBER(5) NOT NULL,
    total_classes    NUMBER(5) NOT NULL,
    CONSTRAINT fk_attendance_student FOREIGN KEY (student_id)
        REFERENCES students (student_id) ON DELETE CASCADE,
    CONSTRAINT chk_classes_attended CHECK (classes_attended >= 0),
    CONSTRAINT chk_total_classes    CHECK (total_classes > 0),
    CONSTRAINT chk_attended_limit   CHECK (classes_attended <= total_classes)
);
