"""Find the runner-up in each subject and report subjects with too few distinct scores.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    subjects = {'Math': [85, 95, 85, 95], 'Lab': [70, 70], 'Python': [60, 81, 78]}
    for subject, marks in subjects.items():
        distinct = sorted(set(marks), reverse=True)
        print(subject, distinct[1] if len(distinct) >= 2 else 'Unavailable')

# Verified sample output:
# Math 85
# Lab Unavailable
# Python 78
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
