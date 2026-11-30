"""Compare match, search and fullmatch including character classes.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    sample = 'roll: 825'
    print(re.match(r'[0-9]+', sample))
    print(re.search(r'[0-9]+', sample).group())
    print(bool(re.fullmatch(r'[^:]+:\s+\d{3}', sample)))

# Verified sample output:
# None
# 825
# True
# Important functions:
# fullmatch(pattern, text) requires a match across the entire input.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
