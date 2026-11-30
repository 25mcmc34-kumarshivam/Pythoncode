"""Assign POS tags to a sentence.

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

    print(nltk.pos_tag(nltk.word_tokenize('Students solve practical problems.')))

# Verified sample output:
# [('Students', 'NNS'), ('solve', 'VBP'), ('practical', 'JJ'), ('problems', 'NNS'), ('.', '.')]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# word_tokenize(text) splits text into tokens, using sentence boundaries by default.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
