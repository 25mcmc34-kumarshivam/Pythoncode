"""Validate exactly the example.edu domain and disallow consecutive local dots.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import re
    pattern = re.compile(r'[a-z0-9]+(?:\.[a-z0-9]+)*@example\.edu', re.IGNORECASE)
    for email in ['a.b@example.edu', 'a..b@example.edu', 'a@lab.example.edu']:
        print(email, bool(pattern.fullmatch(email)))

# Verified sample output:
# a.b@example.edu True
# a..b@example.edu False
# a@lab.example.edu False
# Important functions:
# For regex, compile(pattern, flags=0) returns a reusable Pattern object.
# fullmatch(pattern, text) requires a match across the entire input.
