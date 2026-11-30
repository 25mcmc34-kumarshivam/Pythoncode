"""Use greedy and non-greedy matching across angle brackets.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    sample = '<a>one</a><b>two</b>'
    print(re.findall(r'<.*>', sample))
    print(re.findall(r'<.*?>', sample))

# Verified sample output:
# ['<a>one</a><b>two</b>']
# ['<a>', '</a>', '<b>', '</b>']
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
