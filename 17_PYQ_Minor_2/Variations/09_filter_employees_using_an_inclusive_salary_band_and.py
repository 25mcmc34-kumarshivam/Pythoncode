"""Filter employees using an inclusive salary band and replace departments in a new frame.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    pay = pd.DataFrame({'Empno': [10, 20, 30], 'Salary': [10000, 12000, 14000], 'Deptno': [5, 5, 10]})
    selected = pay.loc[pay['Salary'].between(10000, 12000)].copy()
    selected.loc[:, 'Deptno'] = 25
    print(selected)
    print(pay)

# Verified sample output:
#    Empno  Salary  Deptno
# 0     10   10000      25
# 1     20   12000      25
#    Empno  Salary  Deptno
# 0     10   10000       5
# 1     20   12000       5
# 2     30   14000      10
