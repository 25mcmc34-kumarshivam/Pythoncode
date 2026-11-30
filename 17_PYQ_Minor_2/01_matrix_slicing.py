"""Create a 10 by 10 matrix. Using slicing, extract the upper and lower triangular regions and reverse rows and columns. (5 marks)

Concepts: NumPy, two-dimensional slicing, negative strides
Difficulty: Examination Level
"""

import numpy as np

matrix = np.arange(1, 101).reshape(10, 10)
upper = np.zeros_like(matrix)
lower = np.zeros_like(matrix)
for row in range(matrix.shape[0]):
    # Include the diagonal in both regions.
    upper[row, row:] = matrix[row, row:]
    lower[row, :row + 1] = matrix[row, :row + 1]

if __name__ == '__main__':
    print('Matrix:\n', matrix)
    print('Upper:\n', upper)
    print('Lower:\n', lower)
    print('Rows reversed:\n', matrix[::-1, :])
    print('Columns reversed:\n', matrix[:, ::-1])
    print('Both axes reversed:\n', matrix[::-1, ::-1])

# Expected output:
# Upper first row is 1 through 10. Lower first row is 1 followed by nine zeros. Both axes reversed starts with 100 and ends with 1.
# Explanation:
# reshape(10, 10) needs 100 values. Slice stops are exclusive. np.triu(matrix) and np.tril(matrix) produce the same triangles as alternatives.
