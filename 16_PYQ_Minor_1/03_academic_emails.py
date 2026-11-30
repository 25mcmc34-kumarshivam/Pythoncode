"""Use re to validate a list of email addresses. Accept domains ending in .edu or .org, reject malformed addresses such as those with missing @ or consecutive dots, and print valid and invalid addresses separately. (5 marks)

Concepts: Regex, fullmatch(), lists
Difficulty: Examination Level
"""

import re

# Each dot in the local part must be followed by another nonempty segment.
local = r'[a-z0-9_+%+-]+(?:\.[a-z0-9_+%+-]+)*'
label = r'[a-z0-9](?:[a-z0-9-]*[a-z0-9])?'
pattern = re.compile(rf'{local}@(?:{label}\.)+(?:edu|org)', re.IGNORECASE | re.ASCII)

if __name__ == '__main__':
    addresses = ['student@college.edu', 'team@lab.example.org', 'a..b@college.edu', 'namecollege.edu', 'x@example.com']
    valid = []
    invalid = []
    for address in addresses:
        (valid if pattern.fullmatch(address) else invalid).append(address)
    print('Valid:', valid)
    print('Invalid:', invalid)

# Expected output:
# Valid: ['student@college.edu', 'team@lab.example.org']
# Invalid: ['a..b@college.edu', 'namecollege.edu', 'x@example.com']
# Explanation:
# fullmatch() checks the whole address. Escape a literal dot as \\. and use raw strings for regex patterns.
