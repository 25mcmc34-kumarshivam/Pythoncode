"""Infer item prices from basket totals and verify the fitted charges.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    quantities = np.array([[1, 1], [2, 1]])
    totals = np.array([50, 70])
    prices = np.linalg.solve(quantities, totals)
    print(prices, np.allclose(quantities @ prices, totals))

# Verified sample output:
# [20. 30.] True
# Important functions:
# solve(A, b) finds x in A @ x = b for a square non-singular A.
# allclose(a, b) compares numeric values within tolerances.
