"""Solve x+y=5 and 2x-y=1 and verify the answer.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([[1, 1], [2, -1]])
    b = np.array([5, 1])
    x = np.linalg.solve(a, b)
    print(x, np.allclose(a @ x, b))

# Verified sample output:
# [2. 3.] True
# Important functions:
# solve(A, b) finds x in A @ x = b for a square non-singular A.
# allclose(a, b) compares numeric values within tolerances.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
