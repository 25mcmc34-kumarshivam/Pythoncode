"""Compare Porter stems with verb-aware WordNet lemmas.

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

    stem = PorterStemmer()
    lemma = WordNetLemmatizer()
    print([(word, stem.stem(word), lemma.lemmatize(word, pos='v')) for word in ['went', 'running', 'studies']])

# Verified sample output:
# [('went', 'went', 'go'), ('running', 'run', 'run'), ('studies', 'studi', 'study')]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# stem(word) applies a stemmer to one word and can produce a fragment.
# lemmatize(word, pos='n') uses the given WordNet part of speech. Use 'v' for a verb.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
