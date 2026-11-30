"""Pack, unpack, slice and convert a student tuple.

Concepts: Tuples.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    record = ('Asha', 75, 80)
    name, *marks = record
    print(name, marks, record[-1], record[1:])
    print(tuple(marks), list(record))

# Verified sample output:
# Asha [75, 80] 80 (75, 80)
# (75, 80) ['Asha', 75, 80]
