"""Apply map, filter and reduce to a list of scores.

Concepts: Functions.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    from functools import reduce
    marks = [35, 50, 72]
    print(list(map(lambda mark: mark + 2, marks)))
    print(list(filter(lambda mark: mark >= 40, marks)))
    print(reduce(lambda total, mark: total + mark, marks, 0))

# Verified sample output:
# [37, 52, 74]
# [50, 72]
# 157
