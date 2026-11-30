"""Use remove, pop and clear safely.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a = [10, 20, 20, 30]
    a.remove(20)
    print(a.pop(), a)
    a.clear()
    print(a)

# Verified sample output:
# 30 [10, 20]
# []
