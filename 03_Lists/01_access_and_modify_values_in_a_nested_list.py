"""Access and modify values in a nested list matrix.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    a = [[10, 20], [30, 40]]
    print(a[0][1], a[-1], a[:1])
    a[1][0] = 35
    del a[0][0]
    print(a)

# Verified sample output:
# 20 [30, 40] [[10, 20]]
# [[20], [35, 40]]
