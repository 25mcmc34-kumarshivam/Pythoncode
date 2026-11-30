"""Fit a line to cleaned sales data and report the best-fit projection for month five.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import numpy as np
    import pandas as pd
    frame = pd.DataFrame({'Month': [1, 2, 3, 4], 'Sales': ['21', '25', 'unknown', '32']})
    frame['Sales'] = pd.to_numeric(frame['Sales'], errors='coerce')
    clean = frame.dropna(subset=['Sales'])
    features = np.column_stack((clean['Month'], np.ones(len(clean))))
    coefficients = np.linalg.lstsq(features, clean['Sales'], rcond=None)[0]
    print(round(float(np.array([5, 1]) @ coefficients), 2))

# Verified sample output:
# 35.71
# Important functions:
# dropna(subset=...) drops rows based on missing values in selected columns.
