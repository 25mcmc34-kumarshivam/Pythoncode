"""Load Excel department data and validate a numerical total against a direct NumPy calculation.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    import pandas as pd
    from pathlib import Path
    source = Path(__file__).resolve().parents[1] / 'datasets' / 'employees.xlsx'
    frame = pd.read_excel(source, sheet_name='Employees')
    report = frame.groupby('Dept')['Salary'].sum()
    print(report)
    print(np.isclose(report.sum(), np.sum(frame['Salary'].to_numpy())))

# Verified sample output:
# Dept
# FIN    15000
# HR     12000
# IT     38000
# Name: Salary, dtype: int64
# True
# Important functions:
# read_excel(path, sheet_name=..., usecols=...) chooses a workbook sheet and columns.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
