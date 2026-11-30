"""Parse scores safely and remove invalid values outside 0 to 100.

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

    s = pd.to_numeric(pd.Series(['72', 'bad', '-4', '110']), errors='coerce')
    print(s.where(s.between(0, 100)))

# Verified sample output:
# 0    72.0
# 1     NaN
# 2     NaN
# 3     NaN
# dtype: float64
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# where(condition, true_values, false_values) selects a result element by element.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
