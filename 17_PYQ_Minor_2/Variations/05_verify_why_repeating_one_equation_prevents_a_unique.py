"""Verify why repeating one equation prevents a unique solution.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.array([[1, 2, 3], [2, 4, 6], [1, 0, -1]])
    b = np.array([14, 28, -2])
    rank = np.linalg.matrix_rank(a)
    augmented = np.linalg.matrix_rank(np.column_stack((a, b)))
    print(rank, augmented, 'Infinitely many' if rank == augmented else 'Inconsistent')

# Verified sample output:
# 2 2 Infinitely many
# Important functions:
# matrix_rank(A) estimates the number of independent rows or columns.
