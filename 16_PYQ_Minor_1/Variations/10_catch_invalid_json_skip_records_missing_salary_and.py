"""Catch invalid JSON, skip records missing salary and retain all valid rows above the cutoff.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import json
    text = '[{"name":"Asha","salary":50000},{"name":"Ali"},{"name":"Ravi","salary":90000}]'
    try:
        records = json.loads(text)
    except json.JSONDecodeError as error:
        print('Invalid JSON:', error)
    else:
        selected = []
        for record in records:
            try:
                if record['salary'] > 60000:
                    selected.append(record)
            except KeyError:
                print('Missing salary:', record['name'])
        print(json.dumps(selected))

# Verified sample output:
# Missing salary: Ali
# [{"name": "Ravi", "salary": 90000}]
# Important functions:
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
# json.dumps(value, ...) returns serialized JSON text.
