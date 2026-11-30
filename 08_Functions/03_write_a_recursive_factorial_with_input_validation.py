"""Write a recursive factorial with input validation.

Concepts: Functions.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def factorial(number):
        if number < 0:
            raise ValueError('Use a nonnegative integer')
        if number <= 1:
            return 1
        return number * factorial(number - 1)

    print(factorial(5))

# Verified sample output:
# 120
