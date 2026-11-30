"""Append a reading, insert a replacement candidate and delete the old reading.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.append([10, 20], 30)
    a = np.insert(a, 1, 15)
    print(np.delete(a, 2))

# Verified sample output:
# [10 15 30]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
