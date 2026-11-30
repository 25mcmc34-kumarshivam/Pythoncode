"""Calculate a student's overall mark via a reusable weighted function and guard against invalid weights.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    def weighted(marks, weights):
        if len(marks) != len(weights) or not weights or any(weight < 0 for weight in weights) or sum(weights) <= 0:
            raise ValueError('Supply one nonnegative weight per mark with a positive total')
        return sum(mark * weight for mark, weight in zip(marks, weights)) / sum(weights)

    print(weighted([80, 70, 90], [2, 1, 1]))
    try:
        print(weighted([80, 70], [0, 0]))
    except ValueError as error:
        print(error)

# Verified sample output:
# 80.0
# Supply one nonnegative weight per mark with a positive total
# Important functions:
# zip(first, second) pairs values and stops at the shorter input.
