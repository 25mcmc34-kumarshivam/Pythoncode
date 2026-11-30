"""Validate a classroom password rule with lookaheads.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    pattern = re.compile(r'(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[!@#])[A-Za-z0-9!@#]{8,}')
    print([(password, bool(pattern.fullmatch(password))) for password in ['Practice9!', 'alllower']])

# Verified sample output:
# [('Practice9!', True), ('alllower', False)]
# Important functions:
# For regex, compile(pattern, flags=0) returns a reusable Pattern object.
# fullmatch(pattern, text) requires a match across the entire input.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
