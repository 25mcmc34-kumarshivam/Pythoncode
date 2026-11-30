"""Inspect numbers, text, Boolean and None values.

Concepts: Python Basics.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    values = [12, 2.5, 2 + 3j, True, 'lab', None]
    print([type(value).__name__ for value in values])
    print(isinstance(values[0], int), int('42'), float('2.5'), str(12))

# Verified sample output:
# ['int', 'float', 'complex', 'bool', 'str', 'NoneType']
# True 42 2.5 12
