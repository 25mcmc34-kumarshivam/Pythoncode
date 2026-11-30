"""Identify stock deficits after joining orders to a product inventory.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    orders = pd.DataFrame({'SKU': ['P', 'B', 'P', 'X'], 'Quantity': [4, 2, 10, 1]})
    stock = pd.DataFrame({'SKU': ['P', 'B'], 'Available': [12, 5]})
    totals = orders.groupby('SKU', as_index=False)['Quantity'].sum()
    report = totals.merge(stock, on='SKU', how='left', indicator=True)
    print(report.assign(Shortage=(report['Quantity'] - report['Available']).clip(lower=0)))

# Verified sample output:
#   SKU  Quantity  Available     _merge  Shortage
# 0   B         2        5.0       both       0.0
# 1   P        14       12.0       both       2.0
# 2   X         1        NaN  left_only       NaN
# Important functions:
# merge(other, on=..., how=...) combines matching keys. validate= can check the expected join cardinality.
# assign(Column=values) returns a DataFrame with the new or updated column.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# clip(values, lower, upper) limits each value to the specified range.
