"""Compare the two most frequent filtered words from each paragraph.

Concepts: Variations.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    from collections import Counter
    import re
    paragraphs = ['The lab uses Python, and the students use Python.', 'Data in Python comes in files.']
    stop = {'the', 'and', 'in'}
    for paragraph in paragraphs:
        words = re.findall(r'[a-z]+', paragraph.lower())
        print(Counter(word for word in words if word not in stop).most_common(2))

# Verified sample output:
# [('python', 2), ('lab', 1)]
# [('data', 1), ('python', 1)]
# Important functions:
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# most_common(n) gives up to n (item, count) pairs in descending frequency.
