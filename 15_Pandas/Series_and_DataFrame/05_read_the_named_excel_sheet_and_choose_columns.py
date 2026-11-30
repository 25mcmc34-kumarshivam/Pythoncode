"""Read the named Excel sheet and choose columns.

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

    print(pd.read_excel(DATA / 'employees.xlsx', sheet_name='Employees', usecols=['Name', 'Salary']))

# Verified sample output:
#      Name  Salary
# 0  Sharma   10000
# 1   Reddy   12000
# 2   Varma   11000
# 3    Nair   15000
# 4   Patel   17000
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# read_excel(path, sheet_name=..., usecols=...) chooses a workbook sheet and columns.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
