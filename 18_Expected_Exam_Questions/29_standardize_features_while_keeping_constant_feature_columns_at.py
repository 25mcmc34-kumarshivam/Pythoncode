"""Standardize features while keeping constant feature columns at zero.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    x = np.array([[1, 5, 0], [2, 5, 4], [3, 5, 8]])
    mean = x.mean(axis=0)
    std = x.std(axis=0)
    scaled = np.divide(x - mean, std, out=np.zeros_like(x, dtype=float), where=std != 0)
    print(scaled.round(3))

# Verified sample output:
# [[-1.225  0.    -1.225]
#  [ 0.     0.     0.   ]
#  [ 1.225  0.     1.225]]
