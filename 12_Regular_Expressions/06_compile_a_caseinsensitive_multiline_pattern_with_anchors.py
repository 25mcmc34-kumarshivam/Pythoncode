"""Compile a case-insensitive multiline pattern with anchors.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    pattern = re.compile(r'^(python|numpy)\b', re.IGNORECASE | re.MULTILINE)
    print(pattern.findall('PYTHON practice' + chr(10) + 'NumPy arrays'))

# Verified sample output:
# ['PYTHON', 'NumPy']
# Important functions:
# For regex, compile(pattern, flags=0) returns a reusable Pattern object.
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
