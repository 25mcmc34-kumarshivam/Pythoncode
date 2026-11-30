"""Extract numbers and their character positions.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    text = 'A12 pays 300, B4 pays 9'
    print(re.findall(r'\d+', text))
    print([(match.group(), match.span()) for match in re.finditer(r'\d+', text)])

# Verified sample output:
# ['12', '300', '4', '9']
# [('12', (1, 3)), ('300', (9, 12)), ('4', (15, 16)), ('9', (22, 23))]
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
