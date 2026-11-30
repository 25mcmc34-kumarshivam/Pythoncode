"""Split warranty codes into valid palindrome codes and discarded values.

Concepts: Expected Exam Questions.
Difficulty: Basic.
"""


if __name__ == "__main__":
    codes = [' 12321 ', 'ABBA', ' AB12 ', '!!!', '77']
    valid = []
    rejected = []
    for raw in codes:
        code = raw.strip().upper()
        (valid if code.isalnum() and code == code[::-1] else rejected).append(raw)
    print(valid, rejected)

# Verified sample output:
# [' 12321 ', 'ABBA', '77'] [' AB12 ', '!!!']
