"""Build a table from nested row lists and a NumPy array.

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

    rows = [[10, 72], [20, 80]]
    print(pd.DataFrame(rows, columns=['ID', 'Marks']))
    print(pd.DataFrame(np.array(rows), columns=['ID', 'Marks'], index=['a', 'b']))

# Verified sample output:
#    ID  Marks
# 0  10     72
# 1  20     80
#    ID  Marks
# a  10     72
# b  20     80
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
