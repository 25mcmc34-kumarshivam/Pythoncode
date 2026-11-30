"""Compute row means, column variance and column sample standard deviation.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(1, 10).reshape(3, 3)
    print(a.mean(axis=1), a.var(axis=0), a.std(axis=0, ddof=1))

# Verified sample output:
# [2. 5. 8.] [6. 6. 6.] [3. 3. 3.]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
