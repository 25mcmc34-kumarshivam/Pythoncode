"""Use broadcasting to assign test points to the nearest of two centroids.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    points = np.array([[1, 1], [4, 3], [1, 0]])
    centers = np.array([[0, 0], [4, 4]])
    squared_distances = ((points[:, None] - centers[None, :]) ** 2).sum(axis=2)
    print(squared_distances.argmin(axis=1))

# Verified sample output:
# [0 1 0]
