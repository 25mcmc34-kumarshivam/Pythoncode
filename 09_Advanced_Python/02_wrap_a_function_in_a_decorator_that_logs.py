"""Wrap a function in a decorator that logs calls.

Concepts: Advanced Python.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    from functools import wraps

    def log_calls(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            print('Calling', function.__name__)
            return function(*args, **kwargs)
        return wrapper

    @log_calls
    def square(value):
        return value ** 2

    print(square(5))

# Verified sample output:
# Calling square
# 25
