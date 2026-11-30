"""Filter the minor's JSON records by department and salary and write a new JSON array.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import json
    from pathlib import Path
    from tempfile import TemporaryDirectory
    source = Path(__file__).resolve().parents[1] / 'employees.json'
    records = json.loads(source.read_text(encoding='utf-8'))
    selected = [row for row in records if row.get('department') == 'Engineering' and row.get('salary', 0) >= 75000]
    with TemporaryDirectory() as directory:
        target = Path(directory) / 'output.json'
        target.write_text(json.dumps(selected, indent=2), encoding='utf-8')
        print(target.read_text(encoding='utf-8'))

# Verified sample output:
# [
#   {
#     "id": 1,
#     "firstName": "John",
#     "lastName": "Doe",
#     "department": "Engineering",
#     "position": "Software Engineer",
# ... (full output in the offline index)
# Important functions:
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
# read_text(encoding=...) loads the whole file into a string.
# json.dumps(value, ...) returns serialized JSON text.
# For dictionaries, get(key, default) uses the default when key is absent.
