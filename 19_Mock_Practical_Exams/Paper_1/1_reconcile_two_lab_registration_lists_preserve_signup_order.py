"""Reconcile two lab registration lists, preserve signup order and report duplicate and missing IDs.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    first = [14, 12, 14, 17]
    second = [12, 19, 20]
    print(list(dict.fromkeys(first + second)))
    print('Repeated in first list:', sorted({item for item in first if first.count(item) > 1}))
    print(sorted(set(first) & set(second)))
    print(sorted(set(first) - set(second)))

# Verified sample output:
# [14, 12, 17, 19, 20]
# Repeated in first list: [14]
# [12]
# [14, 17]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
