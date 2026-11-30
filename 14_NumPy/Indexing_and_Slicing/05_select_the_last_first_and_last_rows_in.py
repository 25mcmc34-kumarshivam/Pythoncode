"""Select the last, first and last rows in that order.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.arange(12).reshape(4, 3)[[3, 0, 3]])

# Verified sample output:
# [[ 9 10 11]
#  [ 0  1  2]
#  [ 9 10 11]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
