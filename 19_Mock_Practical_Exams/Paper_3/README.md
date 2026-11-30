# CA518 Mock Practical 3

Time 3 hours. Total 30 marks. Answer every question. If a question uses a sample file, use the repository's datasets folder.

1. Find customers with multiple purchases and rank them by total spending. (5 marks)

   Use purchases `Asha 80, Ravi 60, Asha 45, Nair 100`. Retain customers with at least two purchases and rank by total spending descending.
2. Compare vocabulary overlap of two documents after stopword removal. (10 marks)

   Use `Python is used for data analysis.` and `Pandas is used for data cleaning.`. Remove English stopwords and report both the common words and the intersection-to-union ratio.
3. Compare per-department median and IQR, then find company-wide high salary outliers. (15 marks)

   Use `datasets/employees.csv`. Compute each department's median and interquartile range. Using a company-wide upper fence of Q3 + 1.5 × IQR, list high salary outliers.

## Separate solutions

- [Question 1](1_find_customers_with_multiple_purchases_and_rank_them.py)
- [Question 2](2_compare_vocabulary_overlap_of_two_documents_after_stopword.py)
- [Question 3](3_compare_perdepartment_median_and_iqr_then_find_companywide.py)
