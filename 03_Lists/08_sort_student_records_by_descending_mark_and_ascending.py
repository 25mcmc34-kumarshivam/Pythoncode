"""Sort student records by descending mark and ascending name.

Concepts: Lists.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    print(sorted([('Ravi', 80), ('Asha', 80), ('Zoya', 95)], key=lambda row: (-row[1], row[0])))

# Verified sample output:
# [('Zoya', 95), ('Asha', 80), ('Ravi', 80)]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
