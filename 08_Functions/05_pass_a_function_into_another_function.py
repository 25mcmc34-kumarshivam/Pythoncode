"""Pass a function into another function.

Concepts: Functions.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def summarize(values, operation):
        return operation(values)

    print(summarize([5, 9, 11], max))
    print(summarize([5, 9, 11], sum))

# Verified sample output:
# 11
# 25
