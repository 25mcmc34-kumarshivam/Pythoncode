"""Check eligibility with comparison, Boolean and membership operators.

Concepts: Python Basics.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    score, attendance = 75, 80
    course = 'CA518'
    print(score >= 40 and attendance >= 75)
    print(course in ('CA518', 'CA519'))
    print(not (score == 0 or attendance < 10))

# Verified sample output:
# True
# True
# True
