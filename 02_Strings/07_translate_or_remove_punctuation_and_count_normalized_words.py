"""Translate or remove punctuation and count normalized words.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    from collections import Counter
    from string import punctuation
    text = 'One, one! TWO.'
    translation = str.maketrans({char: ' ' for char in punctuation})
    print(Counter(text.lower().translate(translation).split()))

# Verified sample output:
# Counter({'one': 2, 'two': 1})
# Important functions:
# With strings, split() without an argument collapses runs of whitespace.
