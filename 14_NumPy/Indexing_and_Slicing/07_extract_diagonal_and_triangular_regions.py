"""Extract diagonal and triangular regions.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(1, 10).reshape(3, 3)
    print(np.diag(a))
    print(np.triu(a))
    print(np.tril(a))

# Verified sample output:
# [1 5 9]
# [[1 2 3]
#  [0 5 6]
#  [0 0 9]]
# [[1 0 0]
#  [4 5 0]
#  [7 8 9]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
