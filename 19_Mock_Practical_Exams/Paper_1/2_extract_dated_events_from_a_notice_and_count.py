"""Extract dated events from a notice and count valid events by month.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from collections import Counter
    from datetime import date
    import re
    notice = 'Lab: 2026-03-05. Quiz: 2026-03-19. Mock: 2026-04-01. Typo: 2026-02-31.'
    counts = Counter()
    for candidate in re.findall(r'\b\d{4}-\d{2}-\d{2}\b', notice):
        try:
            counts[date.fromisoformat(candidate).strftime('%Y-%m')] += 1
        except ValueError:
            print('Invalid:', candidate)
    print(sorted(counts.items()))

# Verified sample output:
# Invalid: 2026-02-31
# [('2026-03', 2), ('2026-04', 1)]
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# sorted(iterable, key=..., reverse=...) returns a new list.
