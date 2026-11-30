"""Read employee records, update one salary and write filtered rows to CSV.

Concepts: CSV.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import csv
    from pathlib import Path
    from tempfile import TemporaryDirectory

    source = Path(__file__).resolve().parents[2] / 'datasets' / 'employees.csv'
    with source.open(newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        records = list(reader)
        columns = reader.fieldnames
    for record in records:
        if record['Name'] == 'Reddy':
            record['Salary'] = '13000'
    selected = sorted((row for row in records if int(row['Salary']) > 12000), key=lambda row: -int(row['Salary']))
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'selected.csv'
        with path.open('w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writeheader()
            writer.writerows(selected)
        with path.open(newline='', encoding='utf-8') as file:
            print(list(csv.reader(file)))

# Verified sample output:
# [['ID', 'Name', 'Dept', 'Salary'], ['50', 'Patel', 'IT', '17000'], ['40', 'Nair', 'FIN', '15000'], ['20', 'Reddy', 'HR', '13000']]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# open(path, mode, encoding=...) returns a file handle. Use with to close it automatically.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
