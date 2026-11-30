"""Remove English stopwords from normalized tokens.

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

    blocked = set(stopwords.words('english'))
    print([word for word in words if word not in blocked])

# Verified sample output:
# ['python', 'students', 'solve', 'practical', 'problems', 'lab', 'uses', 'python', 'file', 'work', 'students', 'use', 'python', 'solve', 'practical', 'problems', 'students', 'share', 'results']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
