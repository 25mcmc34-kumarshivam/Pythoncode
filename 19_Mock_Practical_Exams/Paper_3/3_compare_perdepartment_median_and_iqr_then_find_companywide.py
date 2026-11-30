"""Compare per-department median and IQR, then find company-wide high salary outliers.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import pandas as pd
    from pathlib import Path
    frame = pd.read_csv(Path(__file__).resolve().parents[2] / 'datasets' / 'employees.csv')
    print(frame.groupby('Dept')['Salary'].agg(Median='median', IQR=lambda pay: pay.quantile(.75) - pay.quantile(.25)))
    q1, q3 = frame['Salary'].quantile([.25, .75])
    print(frame.loc[frame['Salary'] > q3 + 1.5 * (q3 - q1), 'Name'].tolist())

# Verified sample output:
#        Median     IQR
# Dept
# FIN   15000.0     0.0
# HR    12000.0     0.0
# IT    11000.0  3500.0
# []
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# agg(functions) computes summaries. Named aggregation specifies a source column and operation.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
