"""Classify two singular systems as inconsistent or having infinitely many solutions.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    a = np.array([[1, 2], [2, 4]])
    for b in ([3, 6], [3, 7]):
        rank = np.linalg.matrix_rank(a)
        combined = np.linalg.matrix_rank(np.column_stack((a, b)))
        print('Infinitely many' if rank == combined else 'Inconsistent')

# Verified sample output:
# Infinitely many
# Inconsistent
# Important functions:
# matrix_rank(A) estimates the number of independent rows or columns.
