"""Define default and keyword parameters and return multiple values.

Concepts: Functions.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def bill(price, quantity=1, tax=.05):
        subtotal = price * quantity
        return subtotal, subtotal * (1 + tax)

    print(bill(100))
    print(bill(100, quantity=3, tax=.10))

# Verified sample output:
# (100, 105.0)
# (300, 330.0)
