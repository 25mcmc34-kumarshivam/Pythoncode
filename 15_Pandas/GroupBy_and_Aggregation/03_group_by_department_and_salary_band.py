"""Group by department and salary band.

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

    print(df.assign(Band=np.where(df['Salary'] >= 13000, 'High', 'Standard')).groupby(['Dept', 'Band'])['Salary'].mean())

# Verified sample output:
# Dept  Band
# FIN   High        15000.0
# HR    Standard    12000.0
# IT    High        17000.0
#       Standard    10500.0
# Name: Salary, dtype: float64
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# assign(Column=values) returns a DataFrame with the new or updated column.
# where(condition, true_values, false_values) selects a result element by element.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
