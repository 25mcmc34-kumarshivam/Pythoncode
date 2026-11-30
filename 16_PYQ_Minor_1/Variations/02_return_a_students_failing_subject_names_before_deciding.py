"""Return a student's failing subject names before deciding pass or fail.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    cutoffs = {'Python': 40, 'Math': 50}
    records = {'Ira': {'Python': 70, 'Math': 40}, 'Ali': {'Python': 41, 'Math': 50}}
    for student, marks in records.items():
        failed = [subject for subject, cutoff in cutoffs.items() if marks[subject] < cutoff]
        print(student, failed, 'Fail' if failed else 'Pass')

# Verified sample output:
# Ira ['Math'] Fail
# Ali [] Pass
