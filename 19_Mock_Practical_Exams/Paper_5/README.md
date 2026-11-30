# CA518 Mock Practical 5

Time 3 hours. Total 30 marks. Answer every question. If a question uses a sample file, use the repository's datasets folder.

1. Validate course codes and produce a frequency report by department prefix. (5 marks)

   Use `CA518, CA519, MA520, ca518, CA55, AC1234`. Valid codes have two letters and three digits with a nonzero first digit. Normalize case, print invalid codes, and count valid prefixes.
2. Find the most common normalized words in a lab report after excluding instructor-supplied terms. (10 marks)

   Use `datasets/lab_report.txt` and exclude `the, a, to, and, for, their, lab`. Tokenize alphabetic words and list the five most frequent.
3. Report students failing either attendance or marks and count each failure reason. (5 marks)

   Use `Asha (80,71), Ravi (65,52), Nair (72,33), Das (90,30)` in attendance-percentage and mark order. The respective minima are 75 and 40. Distinguish failures in both categories.
4. Fit a line to cleaned sales data and report the best-fit projection for month five. (10 marks)

   Use month numbers `1, 2, 3, 4` with sales `21, 25, unknown, 32`. Coerce sale values to numeric, drop unknowns, fit a least-squares line with an intercept and predict month five.

## Separate solutions

- [Question 1](1_validate_course_codes_and_produce_a_frequency_report.py)
- [Question 2](2_find_the_most_common_normalized_words_in_a.py)
- [Question 3](3_report_students_failing_either_attendance_or_marks_and.py)
- [Question 4](4_fit_a_line_to_cleaned_sales_data_and.py)
