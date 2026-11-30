"""Reconstruct a matrix from its singular value decomposition.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([[1., 2.], [3., 4.], [5., 6.]])
    u, s, vt = np.linalg.svd(a, full_matrices=False)
    print(s, np.allclose((u * s) @ vt, a))

# Verified sample output:
# [9.52551809 0.51430058] True
# Important functions:
# allclose(a, b) compares numeric values within tolerances.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
