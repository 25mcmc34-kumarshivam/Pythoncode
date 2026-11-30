"""Calculate net checkout charges by applying a bulk discount only to qualifying items.

Concepts: Expected Exam Questions.
Difficulty: Basic.
"""


if __name__ == "__main__":
    products = [('Pen', 12, 10), ('Book', 90, 2), ('Bag', 600, 1)]
    total = 0
    for name, price, count in products:
        charge = price * count * (.9 if count >= 5 else 1)
        total += charge
        print(name, f'{charge:.2f}')
    print(f'Total: {total:.2f}')

# Verified sample output:
# Pen 108.00
# Book 180.00
# Bag 600.00
# Total: 888.00
