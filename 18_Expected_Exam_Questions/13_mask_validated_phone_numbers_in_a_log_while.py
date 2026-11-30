"""Mask validated phone numbers in a log while preserving their final four digits.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    log = 'Contact 9876543210 or 8123456789. Room 1234567890.'
    print(re.sub(r'\b[6-9][0-9]{5}([0-9]{4})\b', lambda match: '*' * 6 + match[1], log))

# Verified sample output:
# Contact ******3210 or ******6789. Room 1234567890.
# Important functions:
# sub(pattern, replacement, text) substitutes matches. The replacement may be a function.
