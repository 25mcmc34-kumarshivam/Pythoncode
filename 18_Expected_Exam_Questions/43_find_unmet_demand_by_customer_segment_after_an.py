"""Find unmet demand by customer segment after an outer merge and flag unknown customers.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    orders = pd.DataFrame({'ID': [1, 2, 4], 'Demand': [10, 8, 2]})
    clients = pd.DataFrame({'ID': [1, 2, 3], 'Group': ['A', 'B', 'A'], 'Cap': [7, 10, 4]})
    report = orders.merge(clients, on='ID', how='outer', indicator=True)
    print(report.assign(Unmet=(report['Demand'] - report['Cap']).clip(lower=0)))

# Verified sample output:
#    ID  Demand Group   Cap      _merge  Unmet
# 0   1    10.0     A   7.0        both    3.0
# 1   2     8.0     B  10.0        both    0.0
# 2   3     NaN     A   4.0  right_only    NaN
# 3   4     2.0   NaN   NaN   left_only    NaN
# Important functions:
# merge(other, on=..., how=...) combines matching keys. validate= can check the expected join cardinality.
# assign(Column=values) returns a DataFrame with the new or updated column.
# clip(values, lower, upper) limits each value to the specified range.
