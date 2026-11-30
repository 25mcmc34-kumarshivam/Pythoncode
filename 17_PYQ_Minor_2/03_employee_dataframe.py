"""Create the employee DataFrame in the paper. Display Empno and Salary, display employees with Salary greater than 12000, create a second DataFrame with a Deptno column, and update Deptno to 25 for every employee. (15 marks)

Concepts: Pandas DataFrame, column selection, boolean filtering, assign(), loc
Difficulty: Examination Level
"""

import pandas as pd

employees = pd.DataFrame({
    'Empno': [10, 20, 30, 40, 50],
    'Ename': ['Sharma', 'Reddy', 'Varma', 'Nair', 'Patel'],
    'Salary': [10000, 12000, 11000, 15000, 17000],
})

if __name__ == '__main__':
    print(employees[['Empno', 'Salary']].to_string(index=False))
    print(employees.loc[employees['Salary'] > 12000].to_string(index=False))
    # The paper leaves the initial department numbers open. Use sample values.
    with_departments = employees.assign(Deptno=[10, 10, 20, 20, 30])
    print(with_departments.to_string(index=False))
    with_departments.loc[:, 'Deptno'] = 25
    print(with_departments.to_string(index=False))

# Expected output:
# Five Empno/Salary pairs are displayed. The salary filter displays Nair and Patel. The final table has Deptno 25 in all five rows.
# Explanation:
# Use double brackets to select multiple columns. assign() returns a new frame. loc[:, 'Deptno'] selects every row for the update. A salary of 12000 is excluded.
