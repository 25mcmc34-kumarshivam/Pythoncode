# CA518 Mock Practical 2

Time 3 hours. Total 30 marks. Answer every question. If a question uses a sample file, use the repository's datasets folder.

1. Reject invalid marks and rank passing students by total with alphabetical tie-breaking. (5 marks)

   Use student marks `Ravi (80,70), Asha (75,75), Nair (101,45), Patel (39,99)`. Marks must be 0 to 100 inclusive. Pass every subject with a minimum of 40. Rank by total descending, then name ascending.
2. Read employee CSV data with the standard library and return the highest-paid employee per department. (10 marks)

   Use `datasets/employees.csv`. Read without Pandas and report each department's highest-paid employee and salary.
3. Compute row means for sensor readings that contain missing values and flag outliers. (5 marks)

   Use `[[20, missing, 24], [30, 31, 45], [10, 11, 9]]`. Ignore missing values when computing each row average and flag positions more than five units from their row average.
4. Convert examination marks from wide format and find the bottom subject for each student. (10 marks)

   Use `Asha (82,73,90), Ravi (74,81,59)` with subjects Python, Math and SQL. Reshape the input to one row per student-subject pair and report each student's lowest-scoring subject.

## Separate solutions

- [Question 1](1_reject_invalid_marks_and_rank_passing_students_by.py)
- [Question 2](2_read_employee_csv_data_with_the_standard_library.py)
- [Question 3](3_compute_row_means_for_sensor_readings_that_contain.py)
- [Question 4](4_convert_examination_marks_from_wide_format_and_find.py)
