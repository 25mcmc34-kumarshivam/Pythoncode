"""Find unique prime IDs in a score log and report their average.

Concepts: Expected Exam Questions.
Difficulty: Basic.
"""


if __name__ == "__main__":
    from math import isqrt
    records = [(2, 80), (4, 70), (7, 60), (7, 65), (9, 92)]
    prime_scores = {}
    for roll, score in records:
        if roll > 1 and all(roll % factor for factor in range(2, isqrt(roll) + 1)):
            prime_scores[roll] = score
    print(sorted(prime_scores), sum(prime_scores.values()) / len(prime_scores) if prime_scores else 0)

# Verified sample output:
# [2, 7] 72.5
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# all(iterable) is true only if every item is truthy. It is also true for an empty iterable.
# range(start, stop, step) excludes stop.
