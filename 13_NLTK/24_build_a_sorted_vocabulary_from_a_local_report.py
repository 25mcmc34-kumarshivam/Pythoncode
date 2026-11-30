"""Build a sorted vocabulary from a local report.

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

    print(sorted(set(words)))

# Verified sample output:
# ['and', 'file', 'for', 'lab', 'practical', 'problems', 'python', 'results', 'share', 'solve', 'students', 'the', 'their', 'to', 'use', 'uses', 'work']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# sorted(iterable, key=..., reverse=...) returns a new list.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
