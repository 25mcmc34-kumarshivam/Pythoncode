"""Search a sequence with nested conditions and skip a deliberately empty case.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    for value in [15, 20, 24]:
        if value % 2 == 0:
            if value % 3 == 0:
                print('Found', value)
                break
        else:
            pass

# Verified sample output:
# Found 24
