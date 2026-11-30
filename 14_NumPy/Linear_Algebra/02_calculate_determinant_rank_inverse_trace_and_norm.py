"""Calculate determinant, rank, inverse, trace and norm.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([[2, 1], [0, 3]])
    print(np.linalg.det(a), np.linalg.matrix_rank(a), np.trace(a), np.linalg.norm(a))
    print(np.linalg.inv(a))

# Verified sample output:
# 6.0 2 5 3.7416573867739413
# [[ 0.5        -0.16666667]
#  [ 0.          0.33333333]]
# Important functions:
# matrix_rank(A) estimates the number of independent rows or columns.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
