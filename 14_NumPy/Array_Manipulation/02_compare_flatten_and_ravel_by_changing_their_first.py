"""Compare flatten and ravel by changing their first values.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(4).reshape(2, 2)
    flat = a.flatten()
    view = a.ravel()
    flat[0] = 99
    view[0] = 22
    print(a, flat)

# Verified sample output:
# [[22  1]
#  [ 2  3]] [99  1  2  3]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
