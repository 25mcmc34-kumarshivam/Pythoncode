"""Use lookbehind and lookahead to extract a monetary amount.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    print(re.findall(r'(?<=Rs )\d+(?= total)', 'Rs 120 total and Rs 40 deposit'))

# Verified sample output:
# ['120']
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
