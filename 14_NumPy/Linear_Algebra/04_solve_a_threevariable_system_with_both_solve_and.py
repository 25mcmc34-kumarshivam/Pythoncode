"""Solve a three-variable system with both solve and inverse.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([[1, 1, 1], [1, 0, 0], [0, 1, 0]])
    b = np.array([6, 1, 2])
    print(np.linalg.solve(a, b), np.linalg.inv(a) @ b)

# Verified sample output:
# [1. 2. 3.] [1. 2. 3.]
# Important functions:
# solve(A, b) finds x in A @ x = b for a square non-singular A.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
