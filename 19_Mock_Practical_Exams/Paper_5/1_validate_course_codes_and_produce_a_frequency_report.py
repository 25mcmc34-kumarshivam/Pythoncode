"""Validate course codes and produce a frequency report by department prefix.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from collections import Counter
    import re
    log = ['CA518', 'CA519', 'MA520', 'ca518', 'CA55', 'AC1234']
    counts = Counter()
    for value in log:
        match = re.fullmatch(r'([A-Z]{2})[1-9][0-9]{2}', value.upper())
        if match:
            counts[match[1]] += 1
        else:
            print('Invalid:', value)
    print(dict(counts))

# Verified sample output:
# Invalid: CA55
# Invalid: AC1234
# {'CA': 3, 'MA': 1}
# Important functions:
# fullmatch(pattern, text) requires a match across the entire input.
