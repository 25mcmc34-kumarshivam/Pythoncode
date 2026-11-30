"""Compare rounding, flooring and ceiling.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([-1.7, 1.25, 2.59])
    print(np.round(a, 1), np.floor(a), np.ceil(a))

# Verified sample output:
# [-1.7  1.2  2.6] [-2.  1.  2.] [-1.  2.  3.]
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
