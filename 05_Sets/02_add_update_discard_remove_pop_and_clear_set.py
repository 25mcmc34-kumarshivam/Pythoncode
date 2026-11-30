"""Add, update, discard, remove, pop and clear set members.

Concepts: Sets.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a = set()
    a.add(2)
    a.update([3, 4])
    a.discard(9)
    a.remove(3)
    clone = a.copy()
    a.clear()
    print(sorted(clone), sorted(a))
    single = {5}
    print(single.pop())

# Verified sample output:
# [2, 4] []
# 5
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
