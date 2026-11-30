"""Compare horizontal, vertical and column stacking of two vectors.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([1, 2])
    b = np.array([3, 4])
    print(np.hstack((a, b)))
    print(np.vstack((a, b)))
    print(np.column_stack((a, b)))

# Verified sample output:
# [1 2 3 4]
# [[1 2]
#  [3 4]]
# [[1 3]
#  [2 4]]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
