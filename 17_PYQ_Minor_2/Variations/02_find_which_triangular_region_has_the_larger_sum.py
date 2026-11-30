"""Find which triangular region has the larger sum after reversing columns.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.arange(1, 26).reshape(5, 5)[:, ::-1]
    upper = np.triu(a, k=1).sum()
    lower = np.tril(a, k=-1).sum()
    print(upper, lower, 'Upper' if upper > lower else 'Lower' if lower > upper else 'Equal')

# Verified sample output:
# 70 190 Lower
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
