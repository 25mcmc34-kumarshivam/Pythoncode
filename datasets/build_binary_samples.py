"""Build the Excel and SQLite copies of the employee CSV.

Concepts: pathlib, DataFrame export, SQLite transactions.
Difficulty: Intermediate.
"""

from contextlib import closing
from pathlib import Path
import sqlite3

import pandas as pd


def main():
    folder = Path(__file__).resolve().parent
    frame = pd.read_csv(folder / 'employees.csv')
    frame.to_excel(folder / 'employees.xlsx', sheet_name='Employees', index=False)
    with closing(sqlite3.connect(folder / 'employees.sqlite')) as connection:
        frame.to_sql('employees', connection, index=False, if_exists='replace')
    print(f'Created two samples with {len(frame)} employees.')


if __name__ == '__main__':
    main()
