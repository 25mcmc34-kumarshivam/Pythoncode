"""Detect a singular system by catching its solve error.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    try:
        np.linalg.solve([[1, 2], [2, 4]], [1, 2])
    except np.linalg.LinAlgError as error:
        print(error)

# Verified sample output:
# Singular matrix
# Important functions:
# solve(A, b) finds x in A @ x = b for a square non-singular A.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
