"""Compare counts for arbitrary two-, three- and four-word phrases.

Concepts: NLTK.
Difficulty: Intermediate.
"""

from pathlib import Path
import nltk
from nltk.corpus import stopwords
from nltk.stem import LancasterStemmer, PorterStemmer, SnowballStemmer, WordNetLemmatizer
from nltk.tokenize import RegexpTokenizer, WhitespaceTokenizer, wordpunct_tokenize


if __name__ == '__main__':
    TEXT = (Path(__file__).resolve().parents[1] / 'datasets' / 'lab_report.txt').read_text(encoding='utf-8')
    words = [word.lower() for word in wordpunct_tokenize(TEXT) if word.isalpha()]

    for size in (2, 3, 4):
        print(size, nltk.FreqDist(nltk.ngrams(words, size)).most_common(2))

# Verified sample output:
# 2 [(('solve', 'practical'), 2), (('practical', 'problems'), 2)]
# 3 [(('solve', 'practical', 'problems'), 2), (('python', 'students', 'solve'), 1)]
# 4 [(('python', 'students', 'solve', 'practical'), 1), (('students', 'solve', 'practical', 'problems'), 1)]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# most_common(n) gives up to n (item, count) pairs in descending frequency.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
