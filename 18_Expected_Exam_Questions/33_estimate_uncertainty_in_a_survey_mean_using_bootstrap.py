"""Estimate uncertainty in a survey mean using bootstrap sampling.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    rng = np.random.default_rng(42)
    scores = np.array([40, 52, 59, 70, 75, 88])
    sample_means = rng.choice(scores, size=(2000, scores.size), replace=True).mean(axis=1)
    print(scores.mean(), np.percentile(sample_means, [2.5, 97.5]).round(2))

# Verified sample output:
# 64.0 [51.82 75.67]
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
