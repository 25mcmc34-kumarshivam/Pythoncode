"""Sample three IDs without replacement and permute the full list.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    rng = np.random.default_rng(42)
    ids = [10, 20, 30, 40]
    print(rng.choice(ids, 3, replace=False))
    print(rng.permutation(ids))

# Verified sample output:
# [40 10 30]
# [40 10 20 30]
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
