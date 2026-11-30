"""Extract ISO-like dates and reject impossible calendar dates.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from datetime import date
    import re
    for candidate in re.findall(r'\b[0-9]{4}-[0-9]{2}-[0-9]{2}\b', '2026-02-29 and 2024-02-29'):
        try:
            print(date.fromisoformat(candidate))
        except ValueError:
            print('Invalid date:', candidate)

# Verified sample output:
# Invalid date: 2026-02-29
# 2024-02-29
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
