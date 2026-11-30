"""Replace department codes and explicitly cast pay to float.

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

    print(df.replace({'Dept': {'IT': 'Engineering', 'HR': 'People'}}).astype({'Salary': float}))

# Verified sample output:
#    ID    Name         Dept   Salary
# 0  10  Sharma  Engineering  10000.0
# 1  20   Reddy       People  12000.0
# 2  30   Varma  Engineering  11000.0
# 3  40    Nair          FIN  15000.0
# 4  50   Patel  Engineering  17000.0
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
