"""Remove punctuation and special characters and identify adjacent repeated words.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    text = 'Python Python, is fun!!!'
    print(re.sub(r'[^\w\s]', '', text))
    print(re.findall(r'\b(\w+)\s+\1\b', text, re.IGNORECASE))

# Verified sample output:
# Python Python is fun
# ['Python']
# Important functions:
# sub(pattern, replacement, text) substitutes matches. The replacement may be a function.
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
