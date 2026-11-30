"""Map department codes to labels with a default for unmatched codes.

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

    print(df['Dept'].map({'IT': 'Technology', 'HR': 'People'}).fillna('Other'))

# Verified sample output:
# 0    Technology
# 1        People
# 2    Technology
# 3         Other
# 4    Technology
# Name: Dept, dtype: str
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# fillna(value) replaces missing values. A Series replacement aligns by index.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
