"""Sort by employee ID in descending index order.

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

    print(df.set_index('ID').sort_index(ascending=False))

# Verified sample output:
#       Name Dept  Salary
# ID
# 50   Patel   IT   17000
# 40    Nair  FIN   15000
# 30   Varma   IT   11000
# 20   Reddy   HR   12000
# 10  Sharma   IT   10000
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
