# CA518 Mock Practical 4

Time 3 hours. Total 30 marks. Answer every question. If a question uses a sample file, use the repository's datasets folder.

1. Find the runner-up in each subject and report subjects with too few distinct scores. (5 marks)

   Use Math `[85,95,85,95]`, Lab `[70,70]` and Python `[60,81,78]`. Runner-up means second-highest distinct mark. Report unavailable when fewer than two distinct marks exist.
2. Audit a nested JSON inventory and export only products with an adequate quantity. (10 marks)

   Use nested JSON with `warehouse` containing `Pen: 7, Bag: 1, Book: 12`. Print the selected items as a JSON object using a minimum quantity of five.
3. Classify two singular systems as inconsistent or having infinitely many solutions. (5 marks)

   For A `[[1,2],[2,4]]`, classify the systems with b `[3,6]` and `[3,7]`. Compare the coefficient and augmented ranks.
4. Calculate monthly product revenue and reshape the results into a month-by-product table. (10 marks)

   Sales rows are `(Jan,P,2,15), (Jan,P,3,15), (Jan,B,1,60), (Feb,P,4,15)` in month, product, units, price order. Fill absent month-product aggregates with zero.

## Separate solutions

- [Question 1](1_find_the_runnerup_in_each_subject_and_report.py)
- [Question 2](2_audit_a_nested_json_inventory_and_export_only.py)
- [Question 3](3_classify_two_singular_systems_as_inconsistent_or_having.py)
- [Question 4](4_calculate_monthly_product_revenue_and_reshape_the_results.py)
