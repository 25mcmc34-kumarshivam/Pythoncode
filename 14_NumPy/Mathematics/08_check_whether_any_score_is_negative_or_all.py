"""Check whether any score is negative or all scores are at most 100.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([0, 50, 101])
    print(np.any(a < 0), np.all(a <= 100))

# Verified sample output:
# False False
# Important functions:
# all(iterable) is true only if every item is truthy. It is also true for an empty iterable.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
