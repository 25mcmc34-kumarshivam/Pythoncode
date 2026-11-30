"""Check palindrome and anagram relations after normalization.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    from collections import Counter
    phrase = 'Never odd or even'
    clean = ''.join(char.lower() for char in phrase if char.isalnum())
    print(clean == clean[::-1])
    print(Counter('listen') == Counter('silent'))

# Verified sample output:
# True
# True
