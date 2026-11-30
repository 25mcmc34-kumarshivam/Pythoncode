"""Extract strictly triangular regions of a 4 by 4 matrix using row slices.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.arange(1, 17).reshape(4, 4)
    upper = np.zeros_like(a)
    lower = np.zeros_like(a)
    for row in range(a.shape[0]):
        upper[row, row + 1:] = a[row, row + 1:]
        lower[row, :row] = a[row, :row]
    print(upper)
    print(lower)

# Verified sample output:
# [[ 0  2  3  4]
#  [ 0  0  7  8]
#  [ 0  0  0 12]
#  [ 0  0  0  0]]
# [[ 0  0  0  0]
#  [ 5  0  0  0]
#  [ 9 10  0  0]
#  [13 14 15  0]]
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# range(start, stop, step) excludes stop.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
