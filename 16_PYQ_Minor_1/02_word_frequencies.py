"""Read a paragraph, remove punctuation, lowercase the text, count each unique word and display the five most frequent words. (10 marks)

Concepts: input(), string translation, Counter
Difficulty: Examination Level
"""

from collections import Counter
from string import punctuation
import unicodedata


def top_words(paragraph):
    # Replace punctuation with spaces so that words on either side stay separate.
    clean = ''.join(' ' if char in punctuation or unicodedata.category(char).startswith('P') else char
                    for char in paragraph.lower())
    return Counter(clean.split()).most_common(5)


if __name__ == '__main__':
    paragraph = input('Paragraph: ')
    for word, count in top_words(paragraph):
        print(word, count)

# Expected output:
# For 'Python, python! is fun.' the rows are python 2, is 1 and fun 1.
# Explanation:
# split() without a separator collapses whitespace. most_common(5) returns up to five pairs, preserving first appearance for ties. Lowercase before counting.
