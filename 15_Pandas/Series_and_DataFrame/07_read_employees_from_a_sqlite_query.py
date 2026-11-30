"""Read employees from a SQLite query.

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

    from contextlib import closing
    import sqlite3
    with closing(sqlite3.connect(DATA / 'employees.sqlite')) as connection:
        print(pd.read_sql_query('SELECT * FROM employees ORDER BY ID', connection))

# Verified sample output:
#    ID    Name Dept  Salary
# 0  10  Sharma   IT   10000
# 1  20   Reddy   HR   12000
# 2  30   Varma   IT   11000
# 3  40    Nair  FIN   15000
# 4  50   Patel   IT   17000
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# read_sql_query(sql, connection, params=...) returns the query result as a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
