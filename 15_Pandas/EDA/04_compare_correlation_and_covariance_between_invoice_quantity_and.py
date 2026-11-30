"""Compare correlation and covariance between invoice quantity and revenue.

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

    a = pd.DataFrame({'Quantity': [2, 4, 3, 7], 'Revenue': [20, 45, 39, 65]})
    print(a.corr())
    print(a.cov())

# Verified sample output:
#           Quantity   Revenue
# Quantity  1.000000  0.965645
# Revenue   0.965645  1.000000
#            Quantity     Revenue
# Quantity   4.666667   38.666667
# Revenue   38.666667  343.583333
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
