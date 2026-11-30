"""Check Armstrong and numeric palindrome properties and count digits.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    for number in (153, 121, 42):
        digits = str(number)
        print(number, len(digits), sum(int(digit) ** len(digits) for digit in digits) == number, digits == digits[::-1])

# Verified sample output:
# 153 3 True False
# 121 3 False True
# 42 2 False False
