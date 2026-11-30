"""Format prices, swap values, and unpack multiple assignments.

Concepts: Python Basics.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    price, quantity = 24.5, 3
    a, b = 'left', 'right'
    a, b = b, a
    print(f'{a} {b}: Rs {price * quantity:.2f}')
    print('{} items'.format(quantity))

# Verified sample output:
# right left: Rs 73.50
# 3 items
