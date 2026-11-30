"""Reshape a reading grid and resize a short array by repeating values.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    print(np.arange(6).reshape(2, 3))
    print(np.resize([5, 7], (2, 3)))

# Verified sample output:
# [[0 1 2]
#  [3 4 5]]
# [[5 7 5]
#  [7 5 7]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
