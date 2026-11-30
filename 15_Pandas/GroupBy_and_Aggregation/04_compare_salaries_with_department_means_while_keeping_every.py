"""Compare salaries with department means while keeping every employee row.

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

    print(df.assign(DeptMean=df.groupby('Dept')['Salary'].transform('mean')))

# Verified sample output:
#    ID    Name Dept  Salary      DeptMean
# 0  10  Sharma   IT   10000  12666.666667
# 1  20   Reddy   HR   12000  12000.000000
# 2  30   Varma   IT   11000  12666.666667
# 3  40    Nair  FIN   15000  15000.000000
# 4  50   Patel   IT   17000  12666.666667
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# assign(Column=values) returns a DataFrame with the new or updated column.
# transform(function) returns group results aligned to the original rows.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
