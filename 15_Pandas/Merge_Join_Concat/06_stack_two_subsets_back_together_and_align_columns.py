"""Stack two subsets back together and align columns from separate frames.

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

    print(pd.concat([df.iloc[:2], df.iloc[2:]], ignore_index=True))
    print(pd.concat([df[['Name']], df[['Salary']]], axis=1))

# Verified sample output:
#    ID    Name Dept  Salary
# 0  10  Sharma   IT   10000
# 1  20   Reddy   HR   12000
# 2  30   Varma   IT   11000
# 3  40    Nair  FIN   15000
# 4  50   Patel   IT   17000
#      Name  Salary
# ... (full output in the offline index)
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
