"""Extract student names and grades with named groups.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    pattern = re.compile(r'(?P<name>[A-Za-z]+):\s*(?P<score>[0-9]+)')
    print([match.groupdict() for match in pattern.finditer('Asha: 82, Ravi: 39')])

# Verified sample output:
# [{'name': 'Asha', 'score': '82'}, {'name': 'Ravi', 'score': '39'}]
# Important functions:
# For regex, compile(pattern, flags=0) returns a reusable Pattern object.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
