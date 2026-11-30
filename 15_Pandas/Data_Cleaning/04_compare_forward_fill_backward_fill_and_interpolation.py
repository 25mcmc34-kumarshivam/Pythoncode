"""Compare forward fill, backward fill and interpolation.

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

    s = pd.Series([10., None, 30.])
    print(s.ffill(), s.bfill(), s.interpolate())

# Verified sample output:
# 0    10.0
# 1    10.0
# 2    30.0
# dtype: float64 0    10.0
# 1    30.0
# 2    30.0
# dtype: float64 0    10.0
# ... (full output in the offline index)
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
