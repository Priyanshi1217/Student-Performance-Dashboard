-- ============================================================================
-- File        : grade_procedure.sql
-- Project     : Student Performance and Attendance Dashboard (PS12)
-- Description : PL/SQL procedures to calculate and update student grades and
--               pass/fail status with exception handling, plus a test block.
-- ============================================================================

SET SERVEROUTPUT ON;

-- 1. Procedure to calculate and update grade & result for a single student
CREATE OR REPLACE PROCEDURE assign_student_grade (
    p_student_id IN VARCHAR2
) AS
    v_python     marks.python_marks%TYPE;
    v_dbms       marks.dbms_marks%TYPE;
    v_dsa        marks.dsa_marks%TYPE;
    v_avg_marks  NUMBER(5, 2);
    v_grade      VARCHAR2(15);
    v_result     VARCHAR2(15);

    e_invalid_marks EXCEPTION;
BEGIN
    SELECT python_marks, dbms_marks, dsa_marks
    INTO v_python, v_dbms, v_dsa
    FROM marks
    WHERE student_id = p_student_id;

    -- Defensive check for marks range
    IF v_python NOT BETWEEN 0 AND 100
       OR v_dbms NOT BETWEEN 0 AND 100
       OR v_dsa NOT BETWEEN 0 AND 100 THEN
        RAISE e_invalid_marks;
    END IF;

    v_avg_marks := ROUND((v_python + v_dbms + v_dsa) / 3, 2);

    IF v_avg_marks >= 90 THEN
        v_grade := 'A+';
    ELSIF v_avg_marks >= 80 THEN
        v_grade := 'A';
    ELSIF v_avg_marks >= 70 THEN
        v_grade := 'B';
    ELSIF v_avg_marks >= 60 THEN
        v_grade := 'C';
    ELSIF v_avg_marks >= 40 THEN
        v_grade := 'D';
    ELSE
        v_grade := 'F';
    END IF;

    IF v_avg_marks >= 40 AND v_python >= 40 AND v_dbms >= 40 AND v_dsa >= 40 THEN
        v_result := 'Pass';
    ELSE
        v_result := 'Fail';
    END IF;

    UPDATE marks
    SET grade = v_grade,
        result_status = v_result
    WHERE student_id = p_student_id;

    DBMS_OUTPUT.PUT_LINE(
        'Updated ' || p_student_id ||
        ' | Avg: ' || v_avg_marks ||
        ' | Grade: ' || v_grade ||
        ' | Result: ' || v_result
    );

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE('Error: No marks record found for Student_ID ' || p_student_id);
    WHEN e_invalid_marks THEN
        DBMS_OUTPUT.PUT_LINE('Error: Invalid marks detected for Student_ID ' || p_student_id);
    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE('Unexpected error for ' || p_student_id || ': ' || SQLERRM);
END assign_student_grade;
/

-- 2. Procedure to calculate grades for all students in the marks table
CREATE OR REPLACE PROCEDURE update_all_grades AS
    v_count NUMBER := 0;
BEGIN
    FOR rec IN (SELECT student_id FROM marks ORDER BY student_id) LOOP
        assign_student_grade(rec.student_id);
        v_count := v_count + 1;
    END LOOP;

    COMMIT;
    DBMS_OUTPUT.PUT_LINE('Total student records graded: ' || v_count);

EXCEPTION
    WHEN OTHERS THEN
        ROLLBACK;
        DBMS_OUTPUT.PUT_LINE('Batch grade update failed: ' || SQLERRM);
END update_all_grades;
/

-- 3. Execution & Demonstration Block
BEGIN
    DBMS_OUTPUT.PUT_LINE('--- Testing single student grade calculation ---');
    assign_student_grade('S001');

    DBMS_OUTPUT.PUT_LINE('--- Testing exception handling with non-existent ID ---');
    assign_student_grade('S999');

    DBMS_OUTPUT.PUT_LINE('--- Updating grades for all students ---');
    update_all_grades;
END;
/

-- 4. Verify updated marks table
SELECT
    student_id,
    python_marks,
    dbms_marks,
    dsa_marks,
    ROUND((python_marks + dbms_marks + dsa_marks) / 3, 2) AS average_marks,
    grade,
    result_status
FROM marks
ORDER BY student_id;
