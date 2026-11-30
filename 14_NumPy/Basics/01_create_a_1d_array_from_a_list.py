"""Create a 1D array from a list.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    print(np.array([12, 15, 18]))

# Verified sample output:
# [12 15 18]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
