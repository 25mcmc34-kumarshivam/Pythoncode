"""Keep all departments with a right join.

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

    print(df.merge(departments, on='Dept', how='right'))

# Verified sample output:
#      ID    Name Dept   Salary  Department
# 0  10.0  Sharma   IT  10000.0  Technology
# 1  30.0   Varma   IT  11000.0  Technology
# 2  50.0   Patel   IT  17000.0  Technology
# 3  20.0   Reddy   HR  12000.0      People
# 4   NaN     NaN  OPS      NaN  Operations
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# merge(other, on=..., how=...) combines matching keys. validate= can check the expected join cardinality.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
