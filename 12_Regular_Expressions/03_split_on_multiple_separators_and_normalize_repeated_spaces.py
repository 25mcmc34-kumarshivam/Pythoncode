"""Split on multiple separators and normalize repeated spaces.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    text = 'Asha,   Ravi / Nair'
    print(re.split(r'\s*[,/]\s*', text))
    print(re.subn(r'\s{2,}', ' ', text))

# Verified sample output:
# ['Asha', 'Ravi', 'Nair']
# ('Asha, Ravi / Nair', 1)
# Important functions:
# With strings, split() without an argument collapses runs of whitespace.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
