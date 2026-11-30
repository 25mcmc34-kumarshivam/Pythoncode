"""Create a database table, insert scores and read a parameterized query into Pandas.

Concepts: SQL.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from contextlib import closing
    import sqlite3
    import pandas as pd

    with closing(sqlite3.connect(':memory:')) as connection:
        with connection:
            connection.execute('CREATE TABLE results (name TEXT, mark INTEGER)')
            connection.executemany('INSERT INTO results VALUES (?, ?)', [('Asha', 81), ('Ravi', 39)])
        print(pd.read_sql_query('SELECT name, mark FROM results WHERE mark >= ? ORDER BY mark DESC', connection, params=(40,)))

# Verified sample output:
#    name  mark
# 0  Asha    81
# Important functions:
# read_sql_query(sql, connection, params=...) returns the query result as a DataFrame.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
