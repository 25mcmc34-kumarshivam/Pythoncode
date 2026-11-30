"""Compare an offset identity-like array and a square identity.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.eye(3, 4, k=1))
    print(np.identity(3))

# Verified sample output:
# [[0. 1. 0. 0.]
#  [0. 0. 1. 0.]
#  [0. 0. 0. 1.]]
# [[1. 0. 0.]
#  [0. 1. 0.]
#  [0. 0. 1.]]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
