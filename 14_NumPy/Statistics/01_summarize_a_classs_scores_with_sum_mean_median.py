"""Summarize a class's scores with sum, mean, median and extremes.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([45, 55, 70, 90])
    print(a.sum(), a.mean(), np.median(a), a.min(), a.max())

# Verified sample output:
# 260 65.0 62.5 45 90
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
