"""Convert Penn tags to WordNet POS codes and lemmatize a sentence.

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

    lemma = WordNetLemmatizer()
    mapping = {'J': 'a', 'N': 'n', 'V': 'v', 'R': 'r'}
    tagged = nltk.pos_tag(words)
    print([lemma.lemmatize(word, mapping.get(tag[0], 'n')) for word, tag in tagged])

# Verified sample output:
# ['python', 'student', 'solve', 'practical', 'problem', 'the', 'lab', 'use', 'python', 'for', 'file', 'work', 'student', 'use', 'python', 'to', 'solve', 'practical', 'problem', 'and', 'the', 'student', 'share', 'their', 'result']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# lemmatize(word, pos='n') uses the given WordNet part of speech. Use 'v' for a verb.
# For dictionaries, get(key, default) uses the default when key is absent.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
