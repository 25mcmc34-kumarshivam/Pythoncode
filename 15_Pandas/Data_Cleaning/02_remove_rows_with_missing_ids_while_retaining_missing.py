"""Remove rows with missing IDs while retaining missing scores.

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

    scores = pd.DataFrame({'ID': [1, None, 3], 'Score': [None, 90, 75]})
    print(scores.dropna(subset=['ID']))

# Verified sample output:
#     ID  Score
# 0  1.0    NaN
# 2  3.0   75.0
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# dropna(subset=...) drops rows based on missing values in selected columns.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
