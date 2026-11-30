"""Sample uniform temperatures and normally distributed errors.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    rng = np.random.default_rng(42)
    print(rng.uniform(20, 30, size=5))
    print(rng.normal(0, 2, size=5))

# Verified sample output:
# [27.73956049 24.3887844  28.5859792  26.97368029 20.94177348]
# [-2.60435901  0.25568081 -0.63248518 -0.03360232 -1.70608786]
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
