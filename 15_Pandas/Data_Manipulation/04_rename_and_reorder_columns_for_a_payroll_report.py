"""Rename and reorder columns for a payroll report.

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

    print(df.rename(columns={'Salary': 'Pay'}).loc[:, ['Pay', 'Name', 'ID', 'Dept']])

# Verified sample output:
#      Pay    Name  ID Dept
# 0  10000  Sharma  10   IT
# 1  12000   Reddy  20   HR
# 2  11000   Varma  30   IT
# 3  15000    Nair  40  FIN
# 4  17000   Patel  50   IT
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
