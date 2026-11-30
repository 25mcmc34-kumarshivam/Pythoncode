"""Identify the highest-revenue product and its share of the total.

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

    totals = sales.groupby('Product')['Revenue'].sum()
    print(totals.idxmax(), (totals / totals.sum()).round(3))

# Verified sample output:
# Book Product
# Book    0.714
# Pen     0.286
# Name: Revenue, dtype: float64
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
