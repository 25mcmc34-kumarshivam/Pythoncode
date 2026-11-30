"""Number paired names and scores using enumerate and zip.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    for rank, (name, score) in enumerate(zip(['Asha', 'Ravi'], [80, 65]), start=1):
        print(rank, name, 'Pass' if score >= 40 else 'Fail')

# Verified sample output:
# 1 Asha Pass
# 2 Ravi Pass
# Important functions:
# enumerate(iterable, start=0) yields an index beside each value.
# zip(first, second) pairs values and stops at the shorter input.
