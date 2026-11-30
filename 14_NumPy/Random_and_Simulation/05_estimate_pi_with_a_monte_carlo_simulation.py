"""Estimate pi with a Monte Carlo simulation.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    rng = np.random.default_rng(42)
    points = rng.random((20000, 2))
    inside = (points ** 2).sum(axis=1) <= 1
    print(round(4 * inside.mean(), 3))

# Verified sample output:
# 3.146
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
