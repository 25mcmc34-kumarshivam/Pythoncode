"""Read an age and print the age next year.

Concepts: Python Basics.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    age = int(input('Age: '))
    print(f'Next year: {age + 1}')

# Verified sample output:
# Age: Next year: 21
# Important functions:
# input(prompt) reads a line as text. Convert it before doing arithmetic.
