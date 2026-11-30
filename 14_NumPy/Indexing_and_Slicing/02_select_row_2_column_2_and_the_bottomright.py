"""Select row 2, column 2 and the bottom-right submatrix.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(9).reshape(3, 3)
    print(a[1, :], a[:, 1], a[1:, 1:])

# Verified sample output:
# [3 4 5] [1 4 7] [[4 5]
#  [7 8]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
