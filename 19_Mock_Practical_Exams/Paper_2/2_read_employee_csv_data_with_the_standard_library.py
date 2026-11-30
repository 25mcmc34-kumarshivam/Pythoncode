"""Read employee CSV data with the standard library and return the highest-paid employee per department.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import csv
    from pathlib import Path
    source = Path(__file__).resolve().parents[2] / 'datasets' / 'employees.csv'
    leaders = {}
    with source.open(newline='', encoding='utf-8') as file:
        for row in csv.DictReader(file):
            department, salary = row['Dept'], int(row['Salary'])
            if department not in leaders or salary > leaders[department][1]:
                leaders[department] = (row['Name'], salary)
    print(leaders)

# Verified sample output:
# {'IT': ('Patel', 17000), 'HR': ('Reddy', 12000), 'FIN': ('Nair', 15000)}
# Important functions:
# open(path, mode, encoding=...) returns a file handle. Use with to close it automatically.
