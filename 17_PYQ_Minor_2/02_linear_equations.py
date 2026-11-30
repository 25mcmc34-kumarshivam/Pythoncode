"""Solve 2x+y-z=8, -3x-y+2z=-11, and -2x+y+2z=-3 using NumPy. Verify whether the matrix is singular or non-singular. (10 marks handwritten)

Concepts: NumPy, determinant, matrix rank, linear solve
Difficulty: Examination Level
"""

import numpy as np

coefficients = np.array([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]])
constants = np.array([8, -11, -3])

if __name__ == '__main__':
    print(f'Determinant: {np.linalg.det(coefficients):g}')
    if np.linalg.matrix_rank(coefficients) == coefficients.shape[0]:
        print('Non-singular')
        solution = np.linalg.solve(coefficients, constants)
        print('x, y, z:', solution.round(8))
        print('Verified:', np.allclose(coefficients @ solution, constants))
    else:
        print('Singular: no unique solution')

# Expected output:
# Determinant: -1
# Non-singular
# x, y, z: [ 2.  3. -1.]
# Verified: True
# Explanation:
# solve(A, b) solves A @ x = b directly. matrix_rank() checks the number of independent rows. allclose() accounts for floating-point rounding. For an invertible matrix, inv(A) @ b is another approach.
