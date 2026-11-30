"""Observe local shadowing and explicitly update a global value.

Concepts: Advanced Python.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    total = 10

    def show_local():
        total = 3
        print(total)

    def add_global(value):
        global total
        total += value

    show_local()
    add_global(5)
    print(total)

# Verified sample output:
# 3
# 15
