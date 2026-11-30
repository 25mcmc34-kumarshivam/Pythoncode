"""Inspect shape, size, labels, types and memory usage.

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

    print(df.shape, df.size, df.columns.tolist(), df.index.tolist())
    print(df.dtypes)
    print(df.memory_usage(deep=True))
    df.info()

# Verified sample output:
# (5, 4) 20 ['ID', 'Name', 'Dept', 'Salary'] [0, 1, 2, 3, 4]
# ID        int64
# Name        str
# Dept        str
# Salary    int64
# dtype: object
# Index     132
# ... (full output in the offline index)
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
