"""Read a file, clean it with regex, tokenize, remove stopwords, stem and lemmatize, then compare the most frequent terms.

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

    import re
    clean = re.sub(r'[^a-z\s]', ' ', TEXT.lower())
    blocked = set(stopwords.words('english'))
    tokens = [word for word in WhitespaceTokenizer().tokenize(clean) if word not in blocked]
    porter = PorterStemmer()
    lemma = WordNetLemmatizer()
    print(nltk.FreqDist(porter.stem(word) for word in tokens).most_common(5))
    print(nltk.FreqDist(lemma.lemmatize(word) for word in tokens).most_common(5))

# Verified sample output:
# [('python', 3), ('student', 3), ('solv', 2), ('practic', 2), ('problem', 2)]
# [('python', 3), ('student', 3), ('solve', 2), ('practical', 2), ('problem', 2)]
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# sub(pattern, replacement, text) substitutes matches. The replacement may be a function.
# most_common(n) gives up to n (item, count) pairs in descending frequency.
# tokenize(text) splits text according to the selected tokenization rule.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
