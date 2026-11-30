"""Split a paragraph into sentences using Punkt.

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

    print(nltk.sent_tokenize(TEXT))

# Verified sample output:
# ['Python students solve practical problems.', 'The lab uses Python for file work.', 'Students use Python to solve practical problems, and the students share their results.']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# sent_tokenize(text) uses a language model to find sentence boundaries.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
