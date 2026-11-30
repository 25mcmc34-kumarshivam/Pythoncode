"""Compare how stemming and lemmatization group verbs from two course notices.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from collections import Counter
    from nltk.stem import PorterStemmer, WordNetLemmatizer
    verbs = 'running ran runs studied studies studying'.split()
    porter = PorterStemmer()
    wordnet = WordNetLemmatizer()
    print(Counter(porter.stem(verb) for verb in verbs))
    print(Counter(wordnet.lemmatize(verb, 'v') for verb in verbs))

# Verified sample output:
# Counter({'studi': 3, 'run': 2, 'ran': 1})
# Counter({'run': 3, 'study': 3})
# Important functions:
# With strings, split() without an argument collapses runs of whitespace.
# stem(word) applies a stemmer to one word and can produce a fragment.
# lemmatize(word, pos='n') uses the given WordNet part of speech. Use 'v' for a verb.
