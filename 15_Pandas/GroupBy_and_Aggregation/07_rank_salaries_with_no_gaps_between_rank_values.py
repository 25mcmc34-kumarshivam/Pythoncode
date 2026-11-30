"""Rank salaries with no gaps between rank values.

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

    print(df.assign(Rank=df['Salary'].rank(method='dense', ascending=False)))

# Verified sample output:
#    ID    Name Dept  Salary  Rank
# 0  10  Sharma   IT   10000   5.0
# 1  20   Reddy   HR   12000   3.0
# 2  30   Varma   IT   11000   4.0
# 3  40    Nair  FIN   15000   2.0
# 4  50   Patel   IT   17000   1.0
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# assign(Column=values) returns a DataFrame with the new or updated column.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
