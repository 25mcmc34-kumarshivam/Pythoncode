"""Summarize and combine lists.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a = [10, 20, 30]
    b = [40, 50]
    print(len(a), min(a), max(a), sum(a))
    print(a + b, a * 2)

# Verified sample output:
# 3 10 30 60
# [10, 20, 30, 40, 50] [10, 20, 30, 10, 20, 30]
