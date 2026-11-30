"""Find repeated adjacent phrases within each sentence without crossing boundaries.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from collections import Counter
    from nltk import bigrams, sent_tokenize, wordpunct_tokenize
    text = 'Practice Python today. Practice Python tomorrow.'
    counts = Counter()
    for sentence in sent_tokenize(text.lower()):
        counts.update(bigrams(word for word in wordpunct_tokenize(sentence) if word.isalpha()))
    print([phrase for phrase, count in counts.items() if count > 1])

# Verified sample output:
# [('practice', 'python')]
# Important functions:
# sent_tokenize(text) uses a language model to find sentence boundaries.
