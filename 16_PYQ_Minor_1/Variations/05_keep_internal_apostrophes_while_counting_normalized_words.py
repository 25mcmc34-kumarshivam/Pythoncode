"""Keep internal apostrophes while counting normalized words.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from collections import Counter
    import re
    text = "Don't skip loops. DON'T skip files."
    print(Counter(re.findall(r"[a-z]+(?:'[a-z]+)*", text.lower())).most_common(5))

# Verified sample output:
# [("don't", 2), ('skip', 2), ('loops', 1), ('files', 1)]
# Important functions:
# most_common(n) gives up to n (item, count) pairs in descending frequency.
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
