"""Keep central values using the 1.5-IQR rule.

Concepts: Pandas.
Difficulty: Intermediate.
"""

from pathlib import Path
import numpy as np
import pandas as pd


if __name__ == '__main__':
    DATA = Path(__file__).resolve().parents[2] / 'datasets'
    df = pd.read_csv(DATA / 'employees.csv')
    departments = pd.DataFrame({'Dept': ['IT', 'HR', 'OPS'], 'Department': ['Technology', 'People', 'Operations']})
    sales = pd.DataFrame({'Product': ['Pen', 'Pen', 'Book', 'Book'], 'Month': ['Jan', 'Feb', 'Jan', 'Feb'], 'Revenue': [30, 40, 90, 85]})

    s = pd.Series([10, 11, 12, 12, 13, 100])
    q1, q3 = s.quantile([.25, .75])
    spread = q3 - q1
    print(s[s.between(q1 - 1.5 * spread, q3 + 1.5 * spread)])

# Verified sample output:
# 0    10
# 1    11
# 2    12
# 3    12
# 4    13
# dtype: int64
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
