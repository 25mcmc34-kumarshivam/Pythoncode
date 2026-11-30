"""Convert and divide input using separate except, else and finally blocks.

Concepts: Exception Handling.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    for raw in ['bad', '0', '2']:
        try:
            result = 10 / int(raw)
        except ValueError:
            print('Expected an integer')
        except ZeroDivisionError:
            print('Expected a nonzero value')
        else:
            print(result)
        finally:
            print('Finished attempt')

# Verified sample output:
# Expected an integer
# Finished attempt
# Expected a nonzero value
# Finished attempt
# 5.0
# Finished attempt
