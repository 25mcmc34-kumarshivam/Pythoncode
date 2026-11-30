"""Compare a Python loop and NumPy vectorization for sum of squares.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    values = np.arange(10000, dtype=np.int64)
    loop_total = sum(int(value) ** 2 for value in values)
    vector_total = (values ** 2).sum()
    print(loop_total, vector_total, loop_total == vector_total)

# Verified sample output:
# 333283335000 333283335000 True
# Important functions:
# arange(start, stop, step) generates regularly spaced values and excludes stop.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
