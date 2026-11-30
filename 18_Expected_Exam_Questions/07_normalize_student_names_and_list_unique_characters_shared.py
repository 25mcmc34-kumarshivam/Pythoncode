"""Normalize student names and list unique characters shared by every name.

Concepts: Expected Exam Questions.
Difficulty: Basic.
"""


if __name__ == "__main__":
    names = ['  Asha ', ' SARAH', 'Harsha  ']
    clean = [name.strip().casefold() for name in names]
    print(clean)
    print(sorted(set.intersection(*(set(name) for name in clean))))

# Verified sample output:
# ['asha', 'sarah', 'harsha']
# ['a', 'h', 's']
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
