"""Find a matrix's two triangular sums without double-counting the diagonal.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    matrix = np.arange(1, 17).reshape(4, 4)
    upper = matrix[np.triu_indices(4, k=1)].sum()
    lower = matrix[np.tril_indices(4, k=-1)].sum()
    diagonal = np.trace(matrix)
    print(upper, lower, diagonal, upper + lower + diagonal == matrix.sum())

# Verified sample output:
# 36 66 34 True
# Important functions:
# reshape(new_shape) needs the same number of elements in the target shape.
# arange(start, stop, step) generates regularly spaced values and excludes stop.
