"""Estimate probabilities for dice and coin tosses.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    rng = np.random.default_rng(42)
    dice = rng.integers(1, 7, size=10000)
    coins = rng.integers(0, 2, size=10000)
    print(round(np.mean(dice == 6), 3), round(coins.mean(), 3))

# Verified sample output:
# 0.162 0.499
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
