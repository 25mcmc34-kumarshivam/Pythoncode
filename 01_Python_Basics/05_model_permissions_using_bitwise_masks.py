"""Model permissions using bitwise masks.

Concepts: Python Basics.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    read, write, execute = 1, 2, 4
    permissions = read
    permissions |= write
    print(bool(permissions & write), permissions ^ read, permissions << 1, execute >> 1, ~permissions)

# Verified sample output:
# True 2 6 2 -4
