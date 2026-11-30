"""Allocate a zero-filled 2-by-3 score table.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.zeros((2, 3), dtype=int))

# Verified sample output:
# [[0 0 0]
#  [0 0 0]]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
