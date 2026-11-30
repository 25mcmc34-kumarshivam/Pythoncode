"""Deduplicate accepted academic email addresses after case normalization.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import re
    pattern = re.compile(r'[a-z]+@[a-z]+\.(?:edu|org)')
    clean = [email.strip().lower() for email in [' A@lab.edu ', 'a@lab.edu', 'a@lab.net', 'b@team.org']]
    print(list(dict.fromkeys(email for email in clean if pattern.fullmatch(email))))

# Verified sample output:
# ['a@lab.edu', 'b@team.org']
# Important functions:
# For regex, compile(pattern, flags=0) returns a reusable Pattern object.
# fullmatch(pattern, text) requires a match across the entire input.
