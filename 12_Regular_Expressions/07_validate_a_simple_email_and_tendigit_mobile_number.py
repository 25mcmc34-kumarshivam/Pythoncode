"""Validate a simple email and ten-digit mobile number.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    for email, mobile in [('x@example.com', '9876543210'), ('x@bad', '12345')]:
        print(bool(re.fullmatch(r'[A-Za-z0-9_+-]+(?:\.[A-Za-z0-9_+-]+)*@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}', email)), bool(re.fullmatch(r'[6-9][0-9]{9}', mobile)))

# Verified sample output:
# True True
# False False
# Important functions:
# fullmatch(pattern, text) requires a match across the entire input.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
