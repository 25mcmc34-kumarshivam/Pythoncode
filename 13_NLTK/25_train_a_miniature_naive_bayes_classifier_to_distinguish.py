"""Train a miniature Naive Bayes classifier to distinguish feedback sentiment.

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

    def features(tokens):
        return {'positive_word': bool(set(tokens) & {'good', 'helpful', 'clear'})}

    examples = [(['good'], 'positive'), (['clear'], 'positive'), (['slow'], 'negative'), (['confusing'], 'negative')]
    classifier = nltk.NaiveBayesClassifier.train([(features(tokens), label) for tokens, label in examples])
    print(classifier.classify(features(['helpful'])))

# Verified sample output:
# positive
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# Common mistake:
# Normalize case before counting words. Download the listed NLTK resources before running corpus-based examples.
