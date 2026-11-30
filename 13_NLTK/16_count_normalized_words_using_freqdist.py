"""Count normalized words using FreqDist.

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

    print(dict(nltk.FreqDist(words)))

# Verified sample output:
# {'python': 3, 'students': 3, 'solve': 2, 'practical': 2, 'problems': 2, 'the': 2, 'lab': 1, 'uses': 1, 'for': 1, 'file': 1, 'work': 1, 'use': 1, 'to': 1, 'and': 1, 'share': 1, 'their': 1, 'results': 1}
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
