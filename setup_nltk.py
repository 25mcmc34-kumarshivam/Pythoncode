"""Download the NLTK resources used by the CA518 examples."""

import nltk

if __name__ == '__main__':
    packages = ['punkt_tab', 'stopwords', 'wordnet', 'averaged_perceptron_tagger_eng']
    for package in packages:
        nltk.download(package, raise_on_error=True)
