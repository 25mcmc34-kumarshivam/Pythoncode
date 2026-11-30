"""Compare matrix addition, subtraction, elementwise multiplication and matrix multiplication.

Concepts: NumPy.
Difficulty: Basic.
"""

import numpy as np


if __name__ == '__main__':
    a = np.array([[1, 2], [3, 4]])
    b = np.array([[2, 0], [1, 2]])
    print(a + b)
    print(a - b)
    print(a * b)
    print(a @ b)
    print(np.dot(a, b))
    print(np.matmul(a, b))

# Verified sample output:
# [[3 2]
#  [4 6]]
# [[-1  2]
#  [ 2  2]]
# [[2 0]
#  [3 8]]
# [[ 4  4]
# ... (full output in the offline index)
# Common mistake:
# Check array shape and the intended axis. A basic slice can share data with the source.
