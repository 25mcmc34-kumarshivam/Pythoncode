"""Pad a label and split it around its first and last separators.

Concepts: Strings.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    s = '07'
    print(s.center(6, '-'), s.ljust(6, '-'), s.rjust(6, '-'), s.zfill(6))
    print('a=b=c'.partition('='), 'a=b=c'.rpartition('='))

# Verified sample output:
# --07-- 07---- ----07 000007
# ('a', '=', 'b=c') ('a=b', '=', 'c')
