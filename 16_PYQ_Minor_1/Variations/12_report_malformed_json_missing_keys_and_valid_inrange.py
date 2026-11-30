"""Report malformed JSON, missing keys and valid in-range salaries distinctly.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import json
    for line in ['{"salary":75000}', '{}', '{', '{"salary":"invalid"}']:
        try:
            salary = json.loads(line)['salary']
            print(60000 <= salary < 90000)
        except (json.JSONDecodeError, KeyError, TypeError) as error:
            print(type(error).__name__)

# Verified sample output:
# True
# KeyError
# JSONDecodeError
# TypeError
# Important functions:
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
