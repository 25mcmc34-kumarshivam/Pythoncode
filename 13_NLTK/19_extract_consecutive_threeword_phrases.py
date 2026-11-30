"""Extract consecutive three-word phrases.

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

    print(list(nltk.trigrams(words)))

# Verified sample output:
# [('python', 'students', 'solve'), ('students', 'solve', 'practical'), ('solve', 'practical', 'problems'), ('practical', 'problems', 'the'), ('problems', 'the', 'lab'), ('the', 'lab', 'uses'), ('lab', 'uses', 'python'), ('uses', 'python', 'for'), ('python', 'for', 'file'), ('for', 'file', 'work'), ('file', 'work', 'students'), ('work', 'students', 'use'), ('students', 'use', 'python'), ('use', 'python', 'to'), ('python', 'to', 'solve'), ('to', 'solve', 'practical'), ('solve', 'practical', 'problems'), ('practical', 'problems', 'and'), ('problems', 'and', 'the'), ('and', 'the', 'students'), ('the', 'students', 'share'), ('students', 'share', 'their'), ('share', 'their', 'results')]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
