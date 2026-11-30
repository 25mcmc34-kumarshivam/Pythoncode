"""Convert a wide sales table back to long format.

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

    wide = sales.pivot(index='Product', columns='Month', values='Revenue').reset_index()
    print(wide.melt(id_vars='Product', var_name='Month', value_name='Revenue'))

# Verified sample output:
#   Product Month  Revenue
# 0    Book   Feb       85
# 1     Pen   Feb       40
# 2    Book   Jan       90
# 3     Pen   Jan       30
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# melt(id_vars=...) keeps identifier columns and stacks the other columns into rows.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
