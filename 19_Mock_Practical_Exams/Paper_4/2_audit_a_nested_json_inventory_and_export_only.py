"""Audit a nested JSON inventory and export only products with an adequate quantity.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import json
    raw = '{"warehouse":{"Pen":7,"Bag":1,"Book":12}}'
    warehouse = json.loads(raw)['warehouse']
    selected = {name: qty for name, qty in warehouse.items() if qty >= 5}
    print(json.dumps(selected, sort_keys=True))

# Verified sample output:
# {"Book": 12, "Pen": 7}
# Important functions:
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
# json.dumps(value, ...) returns serialized JSON text.
