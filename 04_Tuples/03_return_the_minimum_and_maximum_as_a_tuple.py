"""Return the minimum and maximum as a tuple from a function.

Concepts: Tuples.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def bounds(values):
        return min(values), max(values)

    low, high = bounds([70, 35, 80])
    print(low, high)

# Verified sample output:
# 35 80
