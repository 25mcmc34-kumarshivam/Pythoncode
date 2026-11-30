"""Compare slice views and independent copies.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(5)
    view = a[1:]
    clone = view.copy()
    view[0] = 99
    print(a, clone)

# Verified sample output:
# [ 0 99  2  3  4] [1 2 3 4]
# Important functions:
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
