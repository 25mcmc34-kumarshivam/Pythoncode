"""Calculate correlation and covariance between two measurements.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = [1, 3, 4]
    b = [2, 6, 7]
    print(np.corrcoef(a, b))
    print(np.cov(a, b))

# Verified sample output:
# [[1.         0.98974332]
#  [0.98974332 1.        ]]
# [[2.33333333 4.        ]
#  [4.         7.        ]]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
