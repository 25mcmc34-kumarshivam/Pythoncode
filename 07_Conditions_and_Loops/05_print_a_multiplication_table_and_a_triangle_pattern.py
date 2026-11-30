"""Print a multiplication table and a triangle pattern.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    for row in range(1, 5):
        print(' '.join(str(row * col) for col in range(1, 5)))
        print('*' * row)

# Verified sample output:
# 1 2 3 4
# *
# 2 4 6 8
# **
# 3 6 9 12
# ***
# 4 8 12 16
# ****
# Important functions:
# range(start, stop, step) excludes stop.
