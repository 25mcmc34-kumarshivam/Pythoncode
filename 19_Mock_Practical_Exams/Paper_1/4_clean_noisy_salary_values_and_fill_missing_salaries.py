"""Clean noisy salary values and fill missing salaries from department medians.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    data = pd.DataFrame({'Dept': ['IT', 'IT', 'IT', 'HR', 'HR'], 'Pay': ['10000', 'bad', '14000', '12000', None]})
    data['Pay'] = pd.to_numeric(data['Pay'], errors='coerce')
    median = data.groupby('Dept')['Pay'].transform('median')
    print(data.assign(Pay=data['Pay'].fillna(median)))

# Verified sample output:
#   Dept      Pay
# 0   IT  10000.0
# 1   IT  12000.0
# 2   IT  14000.0
# 3   HR  12000.0
# 4   HR  12000.0
# Important functions:
# transform(function) returns group results aligned to the original rows.
# assign(Column=values) returns a DataFrame with the new or updated column.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# fillna(value) replaces missing values. A Series replacement aligns by index.
