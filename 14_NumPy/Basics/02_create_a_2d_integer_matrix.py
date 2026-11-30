"""Create a 2D integer matrix.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    print(np.array([[1, 2], [3, 4]], dtype=int))

# Verified sample output:
# [[1 2]
#  [3 4]]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
