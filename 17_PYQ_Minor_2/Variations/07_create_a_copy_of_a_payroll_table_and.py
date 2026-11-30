"""Create a copy of a payroll table and update the department only for high earners.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    pay = pd.DataFrame({'Empno': [10, 20, 30], 'Salary': [10000, 12000, 14000]})
    new = pay.assign(Deptno=10)
    new.loc[new['Salary'] > 12000, 'Deptno'] = 25
    print(pay[['Empno', 'Salary']])
    print(new)

# Verified sample output:
#    Empno  Salary
# 0     10   10000
# 1     20   12000
# 2     30   14000
#    Empno  Salary  Deptno
# 0     10   10000      10
# 1     20   12000      10
# 2     30   14000      25
# Important functions:
# assign(Column=values) returns a DataFrame with the new or updated column.
