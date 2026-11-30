# CA518 Mock Practical 1

Time 3 hours. Total 30 marks. Answer every question. If a question uses a sample file, use the repository's datasets folder.

1. Reconcile two lab registration lists, preserve signup order and report duplicate and missing IDs. (5 marks)

   Use registration lists `[14, 12, 14, 17]` and `[12, 19, 20]`. Report unique IDs in signup order, repeated IDs in the first list, IDs in both lists, and first-list IDs missing from the second list.
2. Extract dated events from a notice and count valid events by month. (10 marks)

   Use `Lab: 2026-03-05. Quiz: 2026-03-19. Mock: 2026-04-01. Typo: 2026-02-31.`. Extract ISO dates, list invalid dates separately, and count valid dates by year and month.
3. Infer item prices from basket totals and verify the fitted charges. (5 marks)

   Use the quantity matrix `[[1, 1], [2, 1]]` and bill totals `[50, 70]`. Report both prices and verify the computed bill totals.
4. Clean noisy salary values and fill missing salaries from department medians. (10 marks)

   Use departments `IT, IT, IT, HR, HR` with salaries `10000, bad, 14000, 12000, missing` in that order. Convert invalid values to missing and impute by department median.

## Separate solutions

- [Question 1](1_reconcile_two_lab_registration_lists_preserve_signup_order.py)
- [Question 2](2_extract_dated_events_from_a_notice_and_count.py)
- [Question 3](3_infer_item_prices_from_basket_totals_and_verify.py)
- [Question 4](4_clean_noisy_salary_values_and_fill_missing_salaries.py)
