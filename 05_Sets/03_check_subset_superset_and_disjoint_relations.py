"""Check subset, superset and disjoint relations.

Concepts: Sets.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a, b = {2}, {1, 2, 3}
    print(a.issubset(b), a <= b, b.issuperset(a), b >= a, a.isdisjoint({3, 4}))

# Verified sample output:
# True True True True True
