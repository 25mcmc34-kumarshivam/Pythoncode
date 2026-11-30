"""Test shallow and deep copies on nested cells.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    from copy import deepcopy
    a = [[0], [1]]
    shallow = a.copy()
    independent = deepcopy(a)
    a[0].append(9)
    print(shallow, independent)

# Verified sample output:
# [[0, 9], [1]] [[0], [1]]
