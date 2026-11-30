"""Set five evenly spaced sample times from 0 to 1.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.linspace(0, 1, 5))

# Verified sample output:
# [0.   0.25 0.5  0.75 1.  ]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
