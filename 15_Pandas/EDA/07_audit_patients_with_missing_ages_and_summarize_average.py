"""Audit patients with missing ages and summarize average age per ward.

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

    patients = pd.DataFrame({'Ward': ['A', 'B', 'A', 'B'], 'Age': [21, None, 43, 25]})
    print(patients.loc[patients['Age'].isna()])
    print(patients.groupby('Ward')['Age'].mean())

# Verified sample output:
#   Ward  Age
# 1    B  NaN
# Ward
# A    32.0
# B    25.0
# Name: Age, dtype: float64
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
