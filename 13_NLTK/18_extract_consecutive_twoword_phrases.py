"""Extract consecutive two-word phrases.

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

    print(list(nltk.bigrams(words)))

# Verified sample output:
# [('python', 'students'), ('students', 'solve'), ('solve', 'practical'), ('practical', 'problems'), ('problems', 'the'), ('the', 'lab'), ('lab', 'uses'), ('uses', 'python'), ('python', 'for'), ('for', 'file'), ('file', 'work'), ('work', 'students'), ('students', 'use'), ('use', 'python'), ('python', 'to'), ('to', 'solve'), ('solve', 'practical'), ('practical', 'problems'), ('problems', 'and'), ('and', 'the'), ('the', 'students'), ('students', 'share'), ('share', 'their'), ('their', 'results')]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
