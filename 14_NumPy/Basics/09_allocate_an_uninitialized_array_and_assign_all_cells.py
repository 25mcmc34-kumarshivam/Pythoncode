"""Allocate an uninitialized array and assign all cells before reading it.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.empty(3)
    a[:] = [20, 30, 40]
    print(a)

# Verified sample output:
# [20. 30. 40.]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
