"""Combine price and quantity arrays with arithmetic operators.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([12, 20])
    b = np.array([2, 4])
    print(a + b, a - b, a * b, a / b)

# Verified sample output:
# [14 24] [10 16] [24 80] [6. 5.]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
