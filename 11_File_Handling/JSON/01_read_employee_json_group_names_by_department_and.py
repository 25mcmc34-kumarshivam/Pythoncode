"""Read employee JSON, group names by department and round-trip the nested report.

Concepts: JSON.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import json
    from pathlib import Path
    from tempfile import TemporaryDirectory

    source = Path(__file__).resolve().parents[2] / 'datasets' / 'employees.json'
    with source.open(encoding='utf-8') as file:
        rows = json.load(file)
    groups = {}
    for row in rows:
        groups.setdefault(row['Dept'], []).append(row['Name'])
    report = {'employees_by_department': groups}
    print(json.loads(json.dumps(report)))
    with TemporaryDirectory() as directory:
        target = Path(directory) / 'report.json'
        with target.open('w', encoding='utf-8') as file:
            json.dump(report, file, indent=2)
        print(target.read_text(encoding='utf-8'))

# Verified sample output:
# {'employees_by_department': {'IT': ['Sharma', 'Varma', 'Patel'], 'HR': ['Reddy'], 'FIN': ['Nair']}}
# {
#   "employees_by_department": {
#     "IT": [
#       "Sharma",
#       "Varma",
#       "Patel"
# ... (full output in the offline index)
# Important functions:
# open(path, mode, encoding=...) returns a file handle. Use with to close it automatically.
# json.load(file) parses JSON from an open file handle.
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
# json.dumps(value, ...) returns serialized JSON text.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
