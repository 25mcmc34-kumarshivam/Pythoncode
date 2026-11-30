"""Find primes with range, continue, break and loop else.

Concepts: Conditions and Loops.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    for number in range(1, 20):
        if number == 1:
            continue
        for divisor in range(2, int(number ** .5) + 1):
            if number % divisor == 0:
                break
        else:
            print(number, end=' ')
    print()

# Verified sample output:
# 2 3 5 7 11 13 17 19
# Important functions:
# range(start, stop, step) excludes stop.
