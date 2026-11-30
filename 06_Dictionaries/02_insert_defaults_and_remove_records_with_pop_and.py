"""Insert defaults and remove records with pop and popitem.

Concepts: Dictionaries.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    scores = dict.fromkeys(['Asha', 'Ravi'], 0)
    scores.setdefault('Nair', 50)
    clone = scores.copy()
    print(scores.pop('Ravi'), scores.popitem())
    scores.clear()
    print(clone)

# Verified sample output:
# 0 ('Nair', 50)
# {'Asha': 0, 'Ravi': 0, 'Nair': 50}
