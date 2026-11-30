"""Skip incomplete records and tally overall passes and failures.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from collections import Counter
    records = {'Ira': [60, 70, 50], 'Ali': [40, 45], 'Ravi': [90, 80, 39]}
    summary = Counter()
    for student, scores in records.items():
        outcome = 'Incomplete' if len(scores) != 3 else 'Pass' if min(scores) >= 40 else 'Fail'
        print(student, outcome)
        summary[outcome] += 1
    print(dict(summary))

# Verified sample output:
# Ira Pass
# Ali Incomplete
# Ravi Fail
# {'Pass': 1, 'Incomplete': 1, 'Fail': 1}
