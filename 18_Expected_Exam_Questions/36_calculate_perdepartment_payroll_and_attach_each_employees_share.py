"""Calculate per-department payroll and attach each employee's share of it.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    from pathlib import Path
    frame = pd.read_csv(Path(__file__).resolve().parents[1] / 'datasets' / 'employees.csv')
    total = frame.groupby('Dept')['Salary'].transform('sum')
    print(frame.assign(Share=(frame['Salary'] / total).round(3))[['Name', 'Dept', 'Share']])

# Verified sample output:
#      Name Dept  Share
# 0  Sharma   IT  0.263
# 1   Reddy   HR  1.000
# 2   Varma   IT  0.289
# 3    Nair  FIN  1.000
# 4   Patel   IT  0.447
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# transform(function) returns group results aligned to the original rows.
# assign(Column=values) returns a DataFrame with the new or updated column.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
