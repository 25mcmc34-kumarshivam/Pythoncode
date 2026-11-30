"""Add domain-specific words to the English stopwords.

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

    blocked = set(stopwords.words('english')) | {'python', 'lab'}
    print([word for word in words if word not in blocked])

# Verified sample output:
# ['students', 'solve', 'practical', 'problems', 'uses', 'file', 'work', 'students', 'use', 'solve', 'practical', 'problems', 'students', 'share', 'results']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
