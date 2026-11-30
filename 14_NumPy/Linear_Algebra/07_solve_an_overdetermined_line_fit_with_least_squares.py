"""Solve an overdetermined line fit with least squares and pseudoinverse.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.column_stack((np.arange(4), np.ones(4)))
    y = [1, 3, 5, 8]
    fit, residuals, rank, singular_values = np.linalg.lstsq(a, y, rcond=None)
    print(fit, residuals, rank, singular_values)
    print(np.linalg.pinv(a) @ y)

# Verified sample output:
# [2.3 0.8] [0.3] 2 [4.10003045 1.09075677]
# [2.3 0.8]
# Important functions:
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
