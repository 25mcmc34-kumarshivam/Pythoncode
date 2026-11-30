"""Remove all-zero features from a matrix and compute each remaining feature's total.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.array([[0, 0, 1], [0, 2, 0], [0, 4, 1]])
    kept = a[:, np.any(a != 0, axis=0)]
    print(kept)
    print(kept.sum(axis=0))

# Verified sample output:
# [[0 1]
#  [2 0]
#  [4 1]]
# [6 2]
