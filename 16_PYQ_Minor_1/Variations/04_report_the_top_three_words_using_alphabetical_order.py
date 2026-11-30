"""Report the top three words using alphabetical order for ties.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from collections import Counter
    import re
    text = 'Lab, practice; lab! Arrays, functions.'
    counts = Counter(re.findall(r'[a-z]+', text.lower()))
    print(sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:3])

# Verified sample output:
# [('lab', 2), ('arrays', 1), ('functions', 1)]
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# sorted(iterable, key=..., reverse=...) returns a new list.
