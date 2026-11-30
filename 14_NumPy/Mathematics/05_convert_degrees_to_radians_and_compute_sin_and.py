"""Convert degrees to radians and compute sin and cos.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    radians = np.deg2rad([0, 30, 90])
    print(np.sin(radians).round(3), np.cos(radians).round(3))

# Verified sample output:
# [0.  0.5 1. ] [1.    0.866 0.   ]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
