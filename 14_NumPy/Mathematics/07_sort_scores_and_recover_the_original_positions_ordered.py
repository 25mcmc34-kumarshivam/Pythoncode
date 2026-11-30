"""Sort scores and recover the original positions ordered by score.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([50, 20, 50, 81])
    print(np.sort(a), np.argsort(a), np.unique(a), np.argmin(a), np.argmax(a))

# Verified sample output:
# [20 50 50 81] [1 0 2 3] [20 50 81] 1 3
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
