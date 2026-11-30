"""Compute attendance rates per student from a 0/1 attendance log.

Concepts: Pandas.
Difficulty: Intermediate.
"""

from pathlib import Path
import numpy as np
import pandas as pd


if __name__ == '__main__':
    DATA = Path(__file__).resolve().parents[2] / 'datasets'
    df = pd.read_csv(DATA / 'employees.csv')
    departments = pd.DataFrame({'Dept': ['IT', 'HR', 'OPS'], 'Department': ['Technology', 'People', 'Operations']})
    sales = pd.DataFrame({'Product': ['Pen', 'Pen', 'Book', 'Book'], 'Month': ['Jan', 'Feb', 'Jan', 'Feb'], 'Revenue': [30, 40, 90, 85]})

    attendance = pd.DataFrame({'Student': ['Asha', 'Asha', 'Ravi', 'Ravi'], 'Present': [1, 1, 1, 0]})
    print(attendance.groupby('Student')['Present'].mean().mul(100))

# Verified sample output:
# Student
# Asha    100.0
# Ravi     50.0
# Name: Present, dtype: float64
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# groupby(keys) exposes groups for aggregating, transforming, or filtering rows.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
