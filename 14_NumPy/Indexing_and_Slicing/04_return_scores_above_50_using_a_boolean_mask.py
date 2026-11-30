"""Return scores above 50 using a Boolean mask.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([48, 72, 50, 81])
    print(a[a > 50])

# Verified sample output:
# [72 81]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
