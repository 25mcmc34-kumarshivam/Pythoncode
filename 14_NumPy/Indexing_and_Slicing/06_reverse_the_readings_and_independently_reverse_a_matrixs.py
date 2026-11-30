"""Reverse the readings and independently reverse a matrix's axes.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(9).reshape(3, 3)
    print(a.ravel()[::-1])
    print(a[::-1, :])
    print(a[:, ::-1])

# Verified sample output:
# [8 7 6 5 4 3 2 1 0]
# [[6 7 8]
#  [3 4 5]
#  [0 1 2]]
# [[2 1 0]
#  [5 4 3]
#  [8 7 6]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
