"""Apply square roots, powers, exponentials, logs and absolute values.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([1., 4.])
    print(np.sqrt(a), np.power(a, 2), np.exp(a), np.log(a), np.abs(-a))

# Verified sample output:
# [1. 2.] [ 1. 16.] [ 2.71828183 54.59815003] [0.         1.38629436] [1. 4.]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
