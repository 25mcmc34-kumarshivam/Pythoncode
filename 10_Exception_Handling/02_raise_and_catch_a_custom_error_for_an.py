"""Raise and catch a custom error for an out-of-range mark.

Concepts: Exception Handling.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    class InvalidMark(ValueError):
        pass

    def validate(mark):
        if not 0 <= mark <= 100:
            raise InvalidMark(f'Out of range: {mark}')
        return mark

    try:
        print(validate(101))
    except InvalidMark as error:
        print(error)

# Verified sample output:
# Out of range: 101
