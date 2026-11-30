"""Compare Lancaster's aggressive stems with the original forms.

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

    stemmer = LancasterStemmer()
    print({word: stemmer.stem(word) for word in ['running', 'studies', 'happily']})

# Verified sample output:
# {'running': 'run', 'studies': 'study', 'happily': 'happy'}
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# stem(word) applies a stemmer to one word and can produce a fragment.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
