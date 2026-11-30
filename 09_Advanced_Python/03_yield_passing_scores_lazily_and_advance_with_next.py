"""Yield passing scores lazily and advance with next.

Concepts: Advanced Python.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def passing(scores):
        for score in scores:
            if score >= 40:
                yield score

    iterator = iter(passing([20, 60, 80]))
    print(next(iterator))
    print(list(iterator))

# Verified sample output:
# 60
# [80]
