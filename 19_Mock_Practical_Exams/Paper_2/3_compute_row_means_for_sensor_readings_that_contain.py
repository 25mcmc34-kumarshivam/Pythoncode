"""Compute row means for sensor readings that contain missing values and flag outliers.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    readings = np.array([[20, np.nan, 24], [30, 31, 45], [10, 11, 9]])
    means = np.nanmean(readings, axis=1, keepdims=True)
    print(means.ravel())
    print(np.argwhere(np.abs(readings - means) > 5))

# Verified sample output:
# [22.         35.33333333 10.        ]
# [[1 0]
#  [1 2]]
