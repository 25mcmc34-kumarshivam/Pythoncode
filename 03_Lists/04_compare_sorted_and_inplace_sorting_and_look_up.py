"""Compare sorted and in-place sorting and look up a value.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a = [40, 20, 20, 30]
    print(a.index(20), a.count(20), sorted(a))
    a.sort()
    a.reverse()
    print(a)

# Verified sample output:
# 1 2 [20, 20, 30, 40]
# [40, 30, 20, 20]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
