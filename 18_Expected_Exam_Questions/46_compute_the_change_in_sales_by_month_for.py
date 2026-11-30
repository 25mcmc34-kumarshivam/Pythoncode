"""Compute the change in sales by month for each product while treating missing sales as unknown.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    frame = pd.DataFrame({'Product': ['P', 'B', 'P', 'B', 'P'], 'Month': [2, 1, 1, 2, 3], 'Sales': [40, 20, 30, 22, None]})
    chronological = frame.sort_values(['Product', 'Month'])
    print(chronological.assign(Change=chronological.groupby('Product')['Sales'].diff()))

# Verified sample output:
#   Product  Month  Sales  Change
# 1       B      1   20.0     NaN
# 3       B      2   22.0     2.0
# 2       P      1   30.0     NaN
# 0       P      2   40.0    10.0
# 4       P      3    NaN     NaN
# Important functions:
# assign(Column=values) returns a DataFrame with the new or updated column.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
