"""Split readings into equal and nearly equal chunks.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.split(np.arange(6), 3))
    print(np.array_split(np.arange(7), 3))

# Verified sample output:
# [array([0, 1]), array([2, 3]), array([4, 5])]
# [array([0, 1, 2]), array([3, 4]), array([5, 6])]
# Important functions:
# With strings, split() without an argument collapses runs of whitespace.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
