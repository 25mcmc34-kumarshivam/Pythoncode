"""Clean attendance rows, drop duplicates and rank students by percentage.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import pandas as pd
    log = pd.DataFrame({'Student': [' Asha ', 'asha', 'ASHA', 'Ravi', 'Ravi'], 'Day': [1, 1, 2, 1, 2], 'Present': [1, 1, 1, 1, 0]})
    log['Student'] = log['Student'].str.strip().str.title()
    clean = log.drop_duplicates(['Student', 'Day'], keep='last')
    print(clean.groupby('Student')['Present'].mean().mul(100).sort_values(ascending=False))

# Verified sample output:
# Student
# Asha    100.0
# Ravi     50.0
# Name: Present, dtype: float64
# Important functions:
# drop_duplicates(subset=..., keep=...) decides which rows count as duplicates and which copy survives.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
