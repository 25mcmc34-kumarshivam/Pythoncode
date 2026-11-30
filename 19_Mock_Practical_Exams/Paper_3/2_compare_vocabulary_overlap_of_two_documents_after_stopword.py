"""Compare vocabulary overlap of two documents after stopword removal.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from nltk.corpus import stopwords
    from nltk.tokenize import wordpunct_tokenize
    blocked = set(stopwords.words('english'))
    texts = ['Python is used for data analysis.', 'Pandas is used for data cleaning.']
    vocab = [{word for word in wordpunct_tokenize(text.lower()) if word.isalpha() and word not in blocked} for text in texts]
    print(sorted(vocab[0] & vocab[1]))
    print(round(len(vocab[0] & vocab[1]) / len(vocab[0] | vocab[1]), 3))

# Verified sample output:
# ['data', 'used']
# 0.333
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
