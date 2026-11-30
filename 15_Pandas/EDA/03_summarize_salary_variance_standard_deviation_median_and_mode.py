"""Summarize salary variance, standard deviation, median and mode.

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

    pay = df['Salary']
    print(pay.agg(['median', 'std', 'var']))
    print(pay.mode().tolist())

# Verified sample output:
# median    1.200000e+04
# std       2.915476e+03
# var       8.500000e+06
# Name: Salary, dtype: float64
# [10000, 11000, 12000, 15000, 17000]
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# agg(functions) computes summaries. Named aggregation specifies a source column and operation.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
