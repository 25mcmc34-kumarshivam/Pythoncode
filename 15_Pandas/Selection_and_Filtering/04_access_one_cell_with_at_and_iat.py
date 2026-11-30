"""Access one cell with at and iat.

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

    print(df.set_index('ID').at[20, 'Salary'], df.iat[1, 3])

# Verified sample output:
# 12000 12000
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
