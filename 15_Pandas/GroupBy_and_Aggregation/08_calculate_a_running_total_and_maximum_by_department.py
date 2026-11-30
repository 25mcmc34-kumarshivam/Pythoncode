"""Calculate a running total and maximum by department.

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

    groups = df.groupby('Dept')['Salary']
    print(df.assign(RunningTotal=groups.cumsum(), RunningMax=groups.cummax()))

# Verified sample output:
#    ID    Name Dept  Salary  RunningTotal  RunningMax
# 0  10  Sharma   IT   10000         10000       10000
# 1  20   Reddy   HR   12000         12000       12000
# 2  30   Varma   IT   11000         21000       11000
# 3  40    Nair  FIN   15000         15000       15000
# 4  50   Patel   IT   17000         38000       17000
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# assign(Column=values) returns a DataFrame with the new or updated column.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
