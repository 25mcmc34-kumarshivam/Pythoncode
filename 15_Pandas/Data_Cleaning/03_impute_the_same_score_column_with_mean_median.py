"""Impute the same score column with mean, median and mode.

Concepts: Pandas.
Difficulty: Basic.
"""

from pathlib import Path
import numpy as np
import pandas as pd


if __name__ == '__main__':
    DATA = Path(__file__).resolve().parents[2] / 'datasets'
    df = pd.read_csv(DATA / 'employees.csv')
    departments = pd.DataFrame({'Dept': ['IT', 'HR', 'OPS'], 'Department': ['Technology', 'People', 'Operations']})
    sales = pd.DataFrame({'Product': ['Pen', 'Pen', 'Book', 'Book'], 'Month': ['Jan', 'Feb', 'Jan', 'Feb'], 'Revenue': [30, 40, 90, 85]})

    s = pd.Series([10., 10., None, 30., 50.])
    print(s.fillna(s.mean()), s.fillna(s.median()), s.fillna(s.mode().iat[0]))

# Verified sample output:
# 0    10.0
# 1    10.0
# 2    25.0
# 3    30.0
# 4    50.0
# dtype: float64 0    10.0
# 1    10.0
# ... (full output in the offline index)
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# fillna(value) replaces missing values. A Series replacement aligns by index.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
