"""Export a table as CSV and JSON text.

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

    print(df.to_csv(index=False).strip())
    print(df.to_json(orient='records'))

# Verified sample output:
# ID,Name,Dept,Salary
# 10,Sharma,IT,10000
# 20,Reddy,HR,12000
# 30,Varma,IT,11000
# 40,Nair,FIN,15000
# 50,Patel,IT,17000
# [{"ID":10,"Name":"Sharma","Dept":"IT","Salary":10000},{"ID":20,"Name":"Reddy","Dept":"HR","Salary":12000},{"ID":30,"Name":"Varma","Dept":"IT","Salary":11000},{"ID":40,"Name":"Nair","Dept":"FIN","Salary":15000},{"ID":50,"Name":"Patel","Dept":"IT","Salary":17000}]
# Important functions:
# read_csv(path) parses comma-separated data into a DataFrame.
# Common mistake:
# Use parentheses around each comparison in a compound Pandas mask.
