"""Remove duplicates, filter passing scores and find the second-highest distinct score.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    scores = [50, 75, 75, 30, 60]
    print(list(dict.fromkeys(scores)))
    print([score for score in scores if score >= 40])
    print(sorted(set(scores))[-2])

# Verified sample output:
# [50, 75, 30, 60]
# [50, 75, 75, 60]
# 60
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
