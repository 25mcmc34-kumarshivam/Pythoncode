"""Select strictly upper and lower triangular entries.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(1, 10).reshape(3, 3)
    print(a[np.triu_indices(3, 1)])
    print(a[np.tril_indices(3, -1)])

# Verified sample output:
# [2 3 6]
# [4 7 8]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
