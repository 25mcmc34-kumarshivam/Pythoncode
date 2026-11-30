"""Compare set union, intersection, differences and symmetric difference.

Concepts: Sets.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a, b = {1, 2, 4}, {2, 3, 4}
    print(sorted(a | b), sorted(a & b), sorted(a - b), sorted(a ^ b))
    print(a.union(b) == a | b, a.intersection(b) == a & b, a.difference(b) == a - b, a.symmetric_difference(b) == a ^ b)

# Verified sample output:
# [1, 2, 3, 4] [2, 4] [1] [1, 3]
# True True True True
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
