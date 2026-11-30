"""Find employees with matched department names using an inner join.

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

    print(df.merge(departments, on='Dept', how='inner', validate='many_to_one'))

# Verified sample output:
#    ID    Name Dept  Salary  Department
# 0  10  Sharma   IT   10000  Technology
# 1  20   Reddy   HR   12000      People
# 2  30   Varma   IT   11000  Technology
# 3  50   Patel   IT   17000  Technology
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# merge(other, on=..., how=...) combines matching keys. validate= can check the expected join cardinality.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
