"""Clean customer feedback with a regular expression and compare trigrams corpus-wide.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import re
    from nltk import FreqDist, trigrams
    feedback = ['Very good lab, thank you!', 'VERY GOOD LAB; useful examples.']
    phrases = []
    for message in feedback:
        phrases.extend(trigrams(re.findall(r'[a-z]+', message.lower())))
    print(FreqDist(phrases).most_common(3))

# Verified sample output:
# [(('very', 'good', 'lab'), 2), (('good', 'lab', 'thank'), 1), (('lab', 'thank', 'you'), 1)]
# Important functions:
# most_common(n) gives up to n (item, count) pairs in descending frequency.
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
