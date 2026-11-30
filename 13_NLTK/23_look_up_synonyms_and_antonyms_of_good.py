"""Look up synonyms and antonyms of good.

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

    from nltk.corpus import wordnet
    senses = wordnet.synsets('good', pos=wordnet.ADJ)
    synonyms = {lemma.name() for sense in senses for lemma in sense.lemmas()}
    antonyms = {opposite.name() for sense in senses for lemma in sense.lemmas() for opposite in lemma.antonyms()}
    print(sorted(synonyms)[:8])
    print(sorted(antonyms))

# Verified sample output:
# ['adept', 'beneficial', 'dear', 'dependable', 'effective', 'estimable', 'expert', 'full']
# ['bad', 'evil']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# sorted(iterable, key=..., reverse=...) returns a new list.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
