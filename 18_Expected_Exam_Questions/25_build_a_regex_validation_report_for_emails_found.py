"""Build a regex validation report for emails found in employee contact strings.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    contacts = ['Sharma <sharma@uohyd.edu>', 'Patel <p..t@example.org>', 'Nair <nair@example.com>']
    for contact in contacts:
        match = re.search(r'<([^<>]+)>', contact)
        address = match[1] if match else ''
        valid = bool(re.fullmatch(r'[a-z0-9]+(?:\.[a-z0-9]+)*@[a-z0-9]+(?:\.[a-z0-9]+)*\.(?:edu|org)', address))
        print(address or 'Missing', valid)

# Verified sample output:
# sharma@uohyd.edu True
# p..t@example.org False
# nair@example.com False
# Important functions:
# fullmatch(pattern, text) requires a match across the entire input.
