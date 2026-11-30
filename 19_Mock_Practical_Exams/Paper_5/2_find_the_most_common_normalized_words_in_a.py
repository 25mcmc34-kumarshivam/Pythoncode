"""Find the most common normalized words in a lab report after excluding instructor-supplied terms.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from pathlib import Path
    from nltk import FreqDist
    from nltk.tokenize import RegexpTokenizer
    text = (Path(__file__).resolve().parents[2] / 'datasets' / 'lab_report.txt').read_text(encoding='utf-8')
    blocked = {'the', 'a', 'to', 'and', 'for', 'their', 'lab'}
    words = RegexpTokenizer(r'[a-z]+').tokenize(text.lower())
    print(FreqDist(word for word in words if word not in blocked).most_common(5))

# Verified sample output:
# [('python', 3), ('students', 3), ('solve', 2), ('practical', 2), ('problems', 2)]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# tokenize(text) splits text according to the selected tokenization rule.
# most_common(n) gives up to n (item, count) pairs in descending frequency.
