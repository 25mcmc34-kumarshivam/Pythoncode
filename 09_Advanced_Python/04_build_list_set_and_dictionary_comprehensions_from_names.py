"""Build list, set and dictionary comprehensions from names.

Concepts: Advanced Python.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    names = ['Asha', 'Ravi', 'Asha']
    print([name.upper() for name in names], {name[0] for name in names}, {name: len(name) for name in names})

# Verified sample output:
# ['ASHA', 'RAVI', 'ASHA'] {'R', 'A'} {'Asha': 4, 'Ravi': 4}
