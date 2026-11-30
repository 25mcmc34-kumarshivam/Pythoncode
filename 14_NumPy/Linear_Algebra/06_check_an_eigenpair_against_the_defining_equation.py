"""Check an eigenpair against the defining equation.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([[2., 1.], [1., 2.]])
    values, vectors = np.linalg.eigh(a)
    print(values, np.allclose(a @ vectors, vectors * values))

# Verified sample output:
# [1. 3.] True
# Important functions:
# allclose(a, b) compares numeric values within tolerances.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
