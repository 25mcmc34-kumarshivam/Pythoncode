"""Contrast identity and equality with mutable lists.

Concepts: Python Basics.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    first = [1, 2]
    alias = first
    independent = first.copy()
    print(first is alias, first is independent, first == independent)
    alias.append(3)
    print(first)

# Verified sample output:
# True False True
# [1, 2, 3]
