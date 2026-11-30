"""Calculate factorial and Fibonacci values using loops.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    product = 1
    for factor in range(2, 6):
        product *= factor
    print(product)
    a, b = 0, 1
    values = []
    while len(values) < 7:
        values.append(a)
        a, b = b, a + b
    print(values)

# Verified sample output:
# 120
# [0, 1, 1, 2, 3, 5, 8]
# Important functions:
# range(start, stop, step) excludes stop.
