"""Normalize casing and compare casefold with lower.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    s = 'sTraSSe'
    print(s.lower(), s.upper(), s.capitalize(), s.title(), s.swapcase(), 'Straße'.casefold())

# Verified sample output:
# strasse STRASSE Strasse Strasse StRAssE strasse
