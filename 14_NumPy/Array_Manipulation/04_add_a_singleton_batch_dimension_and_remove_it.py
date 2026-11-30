"""Add a singleton batch dimension and remove it.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.expand_dims(np.arange(4), axis=0)
    print(a.shape, np.squeeze(a, axis=0).shape)

# Verified sample output:
# (1, 4) (4,)
# Important functions:
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
