"""Repeat each element and tile the whole pattern.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.repeat([1, 2], 3))
    print(np.tile([1, 2], 3))

# Verified sample output:
# [1 1 1 2 2 2]
# [1 2 1 2 1 2]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
