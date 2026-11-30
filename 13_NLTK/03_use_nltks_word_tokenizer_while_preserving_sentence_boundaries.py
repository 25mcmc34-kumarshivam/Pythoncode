"""Use NLTK's word tokenizer while preserving sentence boundaries from an existing split.

Concepts: NLTK.
Difficulty: Basic.
"""

from pathlib import Path
import nltk
from nltk.corpus import stopwords
from nltk.stem import LancasterStemmer, PorterStemmer, SnowballStemmer, WordNetLemmatizer
from nltk.tokenize import RegexpTokenizer, WhitespaceTokenizer, wordpunct_tokenize


if __name__ == '__main__':
    TEXT = (Path(__file__).resolve().parents[1] / 'datasets' / 'lab_report.txt').read_text(encoding='utf-8')
    words = [word.lower() for word in wordpunct_tokenize(TEXT) if word.isalpha()]

    print(nltk.word_tokenize(TEXT))

# Verified sample output:
# ['Python', 'students', 'solve', 'practical', 'problems', '.', 'The', 'lab', 'uses', 'Python', 'for', 'file', 'work', '.', 'Students', 'use', 'Python', 'to', 'solve', 'practical', 'problems', ',', 'and', 'the', 'students', 'share', 'their', 'results', '.']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# word_tokenize(text) splits text into tokens, using sentence boundaries by default.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
