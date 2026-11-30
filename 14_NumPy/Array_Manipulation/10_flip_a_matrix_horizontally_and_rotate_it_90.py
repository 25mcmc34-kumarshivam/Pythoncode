"""Flip a matrix horizontally and rotate it 90 degrees counterclockwise.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(6).reshape(2, 3)
    print(np.flip(a, axis=1))
    print(np.rot90(a))

# Verified sample output:
# [[2 1 0]
#  [5 4 3]]
# [[2 5]
#  [1 4]
#  [0 3]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
