"""Check text categories including Unicode numeric characters.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    print('abc'.isalpha(), '12'.isdigit(), '½'.isnumeric(), 'ab12'.isalnum(), ' \t'.isspace())
    print('abc'.islower(), 'ABC'.isupper(), 'Hello World'.istitle())

# Verified sample output:
# True True True True True
# True True True
