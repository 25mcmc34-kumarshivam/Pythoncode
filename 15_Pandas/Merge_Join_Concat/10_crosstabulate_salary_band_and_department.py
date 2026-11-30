"""Cross-tabulate salary band and department.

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

    print(pd.crosstab(df['Dept'], np.where(df['Salary'] >= 13000, 'High', 'Standard')))

# Verified sample output:
# col_0  High  Standard
# Dept
# FIN       1         0
# HR        0         1
# IT        1         2
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# where(condition, true_values, false_values) selects a result element by element.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
