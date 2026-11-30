"""Compare ones and a constant-filled column.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.hstack((np.ones((3, 1)), np.full((3, 1), 7))))

# Verified sample output:
# [[1. 7.]
#  [1. 7.]
#  [1. 7.]]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
