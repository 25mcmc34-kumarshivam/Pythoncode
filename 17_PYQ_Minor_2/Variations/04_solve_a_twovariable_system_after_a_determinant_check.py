"""Solve a two-variable system after a determinant check.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.array([[3, 2], [1, -1]])
    b = np.array([12, -1])
    det = np.linalg.det(a)
    if np.isclose(det, 0):
        print('Singular')
    else:
        solution = np.linalg.solve(a, b)
        print(solution, np.allclose(a @ solution, b))

# Verified sample output:
# [2. 3.] True
# Important functions:
# solve(A, b) finds x in A @ x = b for a square non-singular A.
# allclose(a, b) compares numeric values within tolerances.
