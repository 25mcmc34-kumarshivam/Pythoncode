"""Track cumulative expenses and multiplicative growth.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    print(np.cumsum([20, 40, 10]))
    print(np.cumprod([1.1, 1.2, .9]))

# Verified sample output:
# [20 60 70]
# [1.1   1.32  1.188]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
