"""Classify scores with if, elif and else including invalid input.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    score = 78
    if not 0 <= score <= 100:
        print('Invalid')
    elif score >= 75:
        print('Distinction')
    elif score >= 40:
        print('Pass')
    else:
        print('Fail')

# Verified sample output:
# Distinction
