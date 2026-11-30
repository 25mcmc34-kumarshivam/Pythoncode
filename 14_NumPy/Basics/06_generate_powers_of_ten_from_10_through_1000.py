"""Generate powers of ten from 10 through 1000.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.logspace(1, 3, 3))

# Verified sample output:
# [  10.  100. 1000.]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
