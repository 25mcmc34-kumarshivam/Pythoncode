"""Add elements with append, extend and insert.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a = [10, 20]
    a.append(30)
    a.extend([40, 50])
    a.insert(0, 5)
    print(a)

# Verified sample output:
# [5, 10, 20, 30, 40, 50]
