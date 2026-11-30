"""Set the employee ID as index and restore it as a column.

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

    indexed = df.set_index('ID')
    print(indexed)
    print(indexed.reset_index())

# Verified sample output:
#       Name Dept  Salary
# ID
# 10  Sharma   IT   10000
# 20   Reddy   HR   12000
# 30   Varma   IT   11000
# 40    Nair  FIN   15000
# 50   Patel   IT   17000
# ... (full output in the offline index)
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
