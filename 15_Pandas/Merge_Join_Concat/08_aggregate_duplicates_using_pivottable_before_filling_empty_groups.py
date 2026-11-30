"""Aggregate duplicates using pivot_table before filling empty groups.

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

    repeated = pd.concat([sales, sales.iloc[[0]]])
    print(repeated.pivot_table(index='Product', columns='Month', values='Revenue', aggfunc='sum', fill_value=0))

# Verified sample output:
# Month    Feb  Jan
# Product
# Book      85   90
# Pen       40   60
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# pivot_table(index=..., columns=..., values=..., aggfunc=...) summarizes and reshapes records.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
