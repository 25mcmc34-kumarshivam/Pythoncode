"""Deduplicate two classes' IDs and find common members.

Concepts: Sets.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    print(sorted(set([1, 1, 3, 4]) & set([3, 4, 5, 5])))

# Verified sample output:
# [3, 4]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
