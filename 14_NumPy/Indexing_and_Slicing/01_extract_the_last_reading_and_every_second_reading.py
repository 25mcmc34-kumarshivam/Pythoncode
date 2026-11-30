"""Extract the last reading and every second reading.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.arange(10)
    print(a[-1], a[::2])

# Verified sample output:
# 9 [0 2 4 6 8]
# Important functions:
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
