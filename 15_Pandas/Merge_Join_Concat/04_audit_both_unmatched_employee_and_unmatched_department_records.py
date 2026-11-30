"""Audit both unmatched employee and unmatched department records.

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

    print(df.merge(departments, on='Dept', how='outer', indicator=True))

# Verified sample output:
#      ID    Name Dept   Salary  Department      _merge
# 0  40.0    Nair  FIN  15000.0         NaN   left_only
# 1  20.0   Reddy   HR  12000.0      People        both
# 2  10.0  Sharma   IT  10000.0  Technology        both
# 3  30.0   Varma   IT  11000.0  Technology        both
# 4  50.0   Patel   IT  17000.0  Technology        both
# 5   NaN     NaN  OPS      NaN  Operations  right_only
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# merge(other, on=..., how=...) combines matching keys. validate= can check the expected join cardinality.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
