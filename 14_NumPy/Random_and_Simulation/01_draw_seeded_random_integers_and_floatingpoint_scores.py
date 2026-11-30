"""Draw seeded random integers and floating-point scores.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    rng = np.random.default_rng(42)
    print(rng.integers(1, 7, size=6))
    print(rng.random(4))

# Verified sample output:
# [1 5 4 3 3 6]
# [0.69736803 0.09417735 0.97562235 0.7611397 ]
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
