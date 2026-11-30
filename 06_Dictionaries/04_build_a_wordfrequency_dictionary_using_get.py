"""Build a word-frequency dictionary using get.

Concepts: Dictionaries.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    counts = {}
    for word in 'python lab python exam'.split():
        counts[word] = counts.get(word, 0) + 1
    print(counts)

# Verified sample output:
# {'python': 2, 'lab': 1, 'exam': 1}
# Important functions:
# With strings, split() without an argument collapses runs of whitespace.
# For dictionaries, get(key, default) uses the default when key is absent.
