"""Group validated addresses by allowed domain suffix.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    import re
    groups = {'edu': [], 'org': [], 'invalid': []}
    pattern = re.compile(r'[a-z0-9]+@[a-z0-9]+\.(edu|org)', re.IGNORECASE)
    for email in ['A@LAB.EDU', 'b@example.org', 'bad@x.net']:
        match = pattern.fullmatch(email)
        groups[match[1].lower() if match else 'invalid'].append(email)
    print(groups)

# Verified sample output:
# {'edu': ['A@LAB.EDU'], 'org': ['b@example.org'], 'invalid': ['bad@x.net']}
# Important functions:
# For regex, compile(pattern, flags=0) returns a reusable Pattern object.
# fullmatch(pattern, text) requires a match across the entire input.
