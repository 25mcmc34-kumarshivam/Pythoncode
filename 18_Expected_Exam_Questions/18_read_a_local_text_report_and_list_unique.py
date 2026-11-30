"""Read a local text report and list unique sentences containing a target word.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    import re
    text = (Path(__file__).resolve().parents[1] / 'datasets' / 'lab_report.txt').read_text(encoding='utf-8')
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    print(list(dict.fromkeys(sentence for sentence in sentences if re.search(r'\bPython\b', sentence, re.IGNORECASE))))

# Verified sample output:
# ['Python students solve practical problems.', 'The lab uses Python for file work.', 'Students use Python to solve practical problems, and the students share their results.']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# With strings, split() without an argument collapses runs of whitespace.
