"""Count and locate overlapping-looking groups.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    s = 'banana'
    print(s.find('ana'), s.rfind('ana'), s.index('ana'), s.rindex('ana'), s.count('ana'))
    print(s.replace('a', '@', 2), s.startswith('ba'), s.endswith('na'))

# Verified sample output:
# 1 3 1 3 1
# b@n@na True True
