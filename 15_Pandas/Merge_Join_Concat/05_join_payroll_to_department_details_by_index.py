"""Join payroll to department details by index.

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

    print(df.set_index('Dept').join(departments.set_index('Dept')))

# Verified sample output:
#       ID    Name  Salary  Department
# Dept
# IT    10  Sharma   10000  Technology
# HR    20   Reddy   12000      People
# IT    30   Varma   11000  Technology
# FIN   40    Nair   15000         NaN
# IT    50   Patel   17000  Technology
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
