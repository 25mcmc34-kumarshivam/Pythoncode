"""Solve and check two different right-hand sides for the same non-singular matrix.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.array([[2, 1], [1, 2]])
    b = np.array([[5, 3], [4, 3]])
    solutions = np.linalg.solve(a, b)
    print(solutions)
    print(np.allclose(a @ solutions, b))

# Verified sample output:
# [[2. 1.]
#  [1. 1.]]
# True
# Important functions:
# solve(A, b) finds x in A @ x = b for a square non-singular A.
# allclose(a, b) compares numeric values within tolerances.
