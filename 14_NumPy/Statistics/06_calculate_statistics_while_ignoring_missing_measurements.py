"""Calculate statistics while ignoring missing measurements.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([2., np.nan, 8.])
    print(np.isnan(a), np.nansum(a), np.nanmean(a), np.nanmedian(a))

# Verified sample output:
# [False  True False] 10.0 5.0 5.0
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
