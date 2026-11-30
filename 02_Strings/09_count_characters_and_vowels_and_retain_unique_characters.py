"""Count characters and vowels and retain unique characters in input order.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    from collections import Counter
    text = 'education'
    print(Counter(text))
    print(sum(char in 'aeiou' for char in text))
    print(''.join(dict.fromkeys(text)))

# Verified sample output:
# Counter({'e': 1, 'd': 1, 'u': 1, 'c': 1, 'a': 1, 't': 1, 'i': 1, 'o': 1, 'n': 1})
# 5
# education
