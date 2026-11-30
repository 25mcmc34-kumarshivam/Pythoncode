"""Find words of at least seven letters in the practice text file.

Concepts: Regular Expressions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    import re
    source = Path(__file__).resolve().parents[1] / 'datasets' / 'lab_report.txt'
    print(sorted(set(re.findall(r'\b[A-Za-z]{7,}\b', source.read_text(encoding='utf-8').lower()))))

# Verified sample output:
# ['practical', 'problems', 'results', 'students']
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Use a raw string for regex escapes. For validation, check the entire input.
