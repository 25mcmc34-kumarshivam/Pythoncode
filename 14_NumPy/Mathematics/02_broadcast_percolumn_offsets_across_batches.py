"""Broadcast per-column offsets across batches.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    print(np.arange(6).reshape(2, 3) + np.array([10, 20, 30]))

# Verified sample output:
# [[10 21 32]
#  [13 24 35]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
