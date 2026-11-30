"""Extract a row from every layer of a 3D cube.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    print(np.arange(24).reshape(2, 3, 4)[:, 1, 1:3])

# Verified sample output:
# [[ 5  6]
#  [17 18]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
