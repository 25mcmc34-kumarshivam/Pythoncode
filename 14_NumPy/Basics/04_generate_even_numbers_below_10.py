"""Generate even numbers below 10.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.arange(0, 10, 2))

# Verified sample output:
# [0 2 4 6 8]
# Important functions:
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
