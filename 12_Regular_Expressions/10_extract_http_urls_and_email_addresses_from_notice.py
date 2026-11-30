"""Extract HTTP URLs and email addresses from notice text.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    notice = 'See https://example.org/lab or write to tutor@college.edu.'
    print(re.findall(r'https?://[^\s,]+', notice))
    print(re.findall(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', notice))

# Verified sample output:
# ['https://example.org/lab']
# ['tutor@college.edu']
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
