"""Find verbs in a notice using POS tags, then lemmatize and count them.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from nltk import FreqDist, pos_tag, word_tokenize
    from nltk.stem import WordNetLemmatizer
    notice = 'Students write programs and test them. Teachers wrote tests.'
    lemma = WordNetLemmatizer()
    print(FreqDist(lemma.lemmatize(word.lower(), 'v') for word, tag in pos_tag(word_tokenize(notice)) if tag.startswith('VB')).most_common())

# Verified sample output:
# [('test', 1), ('write', 1)]
# Important functions:
# most_common(n) gives up to n (item, count) pairs in descending frequency.
# lemmatize(word, pos='n') uses the given WordNet part of speech. Use 'v' for a verb.
# word_tokenize(text) splits text into tokens, using sentence boundaries by default.
