"""Read an array's metadata and convert it to float.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(6, dtype=np.int32).reshape(2, 3)
    print(a.shape, a.ndim, a.size, a.dtype, a.itemsize, a.nbytes)
    print(a.astype(float))

# Verified sample output:
# (2, 3) 2 6 int32 4 24
# [[0. 1. 2.]
#  [3. 4. 5.]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
