"""Detect duplicate IDs and retain the latest record.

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

    a = pd.concat([df, df.iloc[[0]]], ignore_index=True)
    print(a.duplicated(subset='ID', keep=False))
    print(a.drop_duplicates(subset='ID', keep='last'))

# Verified sample output:
# 0     True
# 1    False
# 2    False
# 3    False
# 4    False
# 5     True
# dtype: bool
# ... (full output in the offline index)
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# drop_duplicates(subset=..., keep=...) decides which rows count as duplicates and which copy survives.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
