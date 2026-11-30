"""Build a stateful closure using nonlocal.

Concepts: Advanced Python.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def make_counter():
        count = 0

        def increment():
            nonlocal count
            count += 1
            return count

        return increment

    counter = make_counter()
    print(counter(), counter())

# Verified sample output:
# 1 2
