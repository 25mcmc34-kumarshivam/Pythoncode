"""Strip whitespace and split on delimiters.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    s = '  A,B,C  '
    print(repr(s.lstrip()), repr(s.rstrip()), s.strip().split(',', 1), s.strip().rsplit(',', 1))
    print('-'.join(('A' + chr(10) + 'B').splitlines()))

# Verified sample output:
# 'A,B,C  ' '  A,B,C' ['A', 'B,C'] ['A,B', 'C']
# A-B
# Important functions:
# With strings, split() without an argument collapses runs of whitespace.
