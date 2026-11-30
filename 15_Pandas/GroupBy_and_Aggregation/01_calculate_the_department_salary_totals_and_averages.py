"""Calculate the department salary totals and averages.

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

    print(df.groupby('Dept')['Salary'].agg(['sum', 'mean']))

# Verified sample output:
#         sum          mean
# Dept
# FIN   15000  15000.000000
# HR    12000  12000.000000
# IT    38000  12666.666667
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# agg(functions) computes summaries. Named aggregation specifies a source column and operation.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
