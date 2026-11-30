"""Map records to pass or fail with a different cutoff for each course.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    minimums = (40, 50, 45)
    records = [('Ira', (60, 48, 70)), ('Ali', (40, 50, 45))]
    print({name: 'Pass' if all(mark >= minimum for mark, minimum in zip(marks, minimums)) else 'Fail' for name, marks in records})

# Verified sample output:
# {'Ira': 'Fail', 'Ali': 'Pass'}
# Important functions:
# all(iterable) is true only if every item is truthy. It is also true for an empty iterable.
# zip(first, second) pairs values and stops at the shorter input.
