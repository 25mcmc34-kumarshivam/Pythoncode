"""Form the upper triangular part of a reversed rectangular matrix.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.arange(1, 13).reshape(3, 4)[::-1, ::-1]
    upper = np.zeros_like(a)
    for row in range(a.shape[0]):
        upper[row, row:] = a[row, row:]
    print(a)
    print(upper)

# Verified sample output:
# [[12 11 10  9]
#  [ 8  7  6  5]
#  [ 4  3  2  1]]
# [[12 11 10  9]
#  [ 0  7  6  5]
#  [ 0  0  2  1]]
# Important functions:
# range(start, stop, step) excludes stop.
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
