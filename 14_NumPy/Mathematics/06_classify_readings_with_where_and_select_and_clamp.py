"""Classify readings with where and select and clamp the input to a valid range.

Concepts: NumPy.
Difficulty: Intermediate.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([-8, 25, 80, 120])
    print(np.where(a >= 50, 'pass', 'fail'))
    print(np.select([a >= 75, a >= 50], ['A', 'B'], default='C'))
    print(np.clip(a, 0, 100))

# Verified sample output:
# ['fail' 'fail' 'pass' 'pass']
# ['C' 'C' 'A' 'A']
# [  0  25  80 100]
# Important functions:
# where(condition, true_values, false_values) selects a result element by element.
# clip(values, lower, upper) limits each value to the specified range.
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
