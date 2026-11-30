"""Collect flexible positional and keyword arguments.

Concepts: Functions.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    def report(name, *scores, **details):
        print(name, sum(scores), details)

    report('Asha', 60, 80, section='A')

# Verified sample output:
# Asha 140 {'section': 'A'}
