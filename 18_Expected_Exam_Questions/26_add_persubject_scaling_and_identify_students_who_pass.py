"""Add per-subject scaling and identify students who pass every weighted exam.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    scores = np.array([[82, 55, 66], [38, 90, 70], [45, 60, 75]])
    scaled = np.clip(scores + [2, 0, 5], 0, 100)
    print(scaled)
    print(np.flatnonzero((scaled >= 40).all(axis=1)) + 1)

# Verified sample output:
# [[84 55 71]
#  [40 90 75]
#  [47 60 80]]
# [1 2 3]
# Important functions:
# clip(values, lower, upper) limits each value to the specified range.
# all(iterable) is true only if every item is truthy. It is also true for an empty iterable.
