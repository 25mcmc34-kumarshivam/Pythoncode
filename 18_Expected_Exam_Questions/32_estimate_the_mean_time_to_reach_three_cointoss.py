"""Estimate the mean time to reach three coin-toss successes over repeated trials.

Concepts: Expected Exam Questions.
Difficulty: Advanced.
"""


if __name__ == "__main__":
    import numpy as np
    rng = np.random.default_rng(42)
    waiting_times = rng.negative_binomial(3, .5, size=10000) + 3
    print(round(waiting_times.mean(), 2), np.quantile(waiting_times, [.5, .9]))

# Verified sample output:
# 6.01 [5. 9.]
# Important functions:
# default_rng(seed) creates a repeatable random generator for seeded examples.
