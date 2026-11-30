"""Add department numbers by mapping employee IDs and provide a default for unmatched IDs.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    pay = pd.DataFrame({'Empno': [10, 20, 30], 'Salary': [10000, 12000, 14000]})
    department = pay['Empno'].map({10: 20, 30: 30}).fillna(25).astype(int)
    print(pay.assign(Deptno=department))

# Verified sample output:
#    Empno  Salary  Deptno
# 0     10   10000      20
# 1     20   12000      25
# 2     30   14000      30
# Important functions:
# assign(Column=values) returns a DataFrame with the new or updated column.
# fillna(value) replaces missing values. A Series replacement aligns by index.
