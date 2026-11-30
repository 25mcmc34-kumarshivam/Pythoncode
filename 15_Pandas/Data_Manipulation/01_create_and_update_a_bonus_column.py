"""Create and update a bonus column.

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

    result = df.assign(Bonus=df['Salary'] * .10)
    result.loc[result['Dept'] == 'IT', 'Bonus'] *= 2
    print(result)

# Verified sample output:
#    ID    Name Dept  Salary   Bonus
# 0  10  Sharma   IT   10000  2000.0
# 1  20   Reddy   HR   12000  1200.0
# 2  30   Varma   IT   11000  2200.0
# 3  40    Nair  FIN   15000  1500.0
# 4  50   Patel   IT   17000  3400.0
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# assign(Column=values) returns a DataFrame with the new or updated column.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
