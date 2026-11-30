"""Reject invalid marks and rank passing students by total with alphabetical tie-breaking.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    records = [('Ravi', [80, 70]), ('Asha', [75, 75]), ('Nair', [101, 45]), ('Patel', [39, 99])]
    eligible = []
    for name, scores in records:
        if any(score < 0 or score > 100 for score in scores):
            print('Invalid:', name)
        elif all(score >= 40 for score in scores):
            eligible.append((name, sum(scores)))
    print(sorted(eligible, key=lambda row: (-row[1], row[0])))

# Verified sample output:
# Invalid: Nair
# [('Asha', 150), ('Ravi', 150)]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# all(iterable) is true only if every item is truthy. It is also true for an empty iterable.
