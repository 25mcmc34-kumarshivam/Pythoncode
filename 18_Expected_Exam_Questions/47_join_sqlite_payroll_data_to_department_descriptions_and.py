"""Join SQLite payroll data to department descriptions and show the largest department total.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    from contextlib import closing
    from pathlib import Path
    import sqlite3
    source = Path(__file__).resolve().parents[1] / 'datasets' / 'employees.sqlite'
    with closing(sqlite3.connect(source)) as connection:
        payroll = pd.read_sql_query('SELECT Dept, SUM(Salary) AS Total FROM employees GROUP BY Dept', connection)
    names = pd.DataFrame({'Dept': ['IT', 'HR', 'FIN'], 'Name': ['Technology', 'People', 'Finance']})
    print(payroll.merge(names, on='Dept', validate='one_to_one').nlargest(1, 'Total'))

# Verified sample output:
#   Dept  Total        Name
# 2   IT  38000  Technology
# Important functions:
# read_sql_query(sql, connection, params=...) returns the query result as a DataFrame.
# merge(other, on=..., how=...) combines matching keys. validate= can check the expected join cardinality.
