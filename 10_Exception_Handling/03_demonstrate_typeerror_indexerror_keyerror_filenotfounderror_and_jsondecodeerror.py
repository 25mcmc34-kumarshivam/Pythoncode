"""Demonstrate TypeError, IndexError, KeyError, FileNotFoundError and JSONDecodeError.

Concepts: Exception Handling.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    import json
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as directory:
        operations = [lambda: 1 + 'a', lambda: [][0], lambda: {}['mark'], lambda: (Path(directory) / 'missing.txt').read_text(), lambda: json.loads('[')]
        for operation in operations:
            try:
                operation()
            except (TypeError, IndexError, KeyError, FileNotFoundError, json.JSONDecodeError) as error:
                print(type(error).__name__)

# Verified sample output:
# TypeError
# IndexError
# KeyError
# FileNotFoundError
# JSONDecodeError
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# json.loads(text) parses a JSON string and raises JSONDecodeError on invalid syntax.
