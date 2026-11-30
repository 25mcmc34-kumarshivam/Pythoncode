"""Compare percentiles, quantiles and a weighted average.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = [50, 70, 90]
    print(np.percentile(a, 75), np.quantile(a, .75), np.average(a, weights=[1, 2, 1]))

# Verified sample output:
# 80.0 80.0 70.0
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
