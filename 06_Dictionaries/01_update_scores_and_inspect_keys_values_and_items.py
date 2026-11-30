"""Update scores and inspect keys, values and items.

Concepts: Dictionaries.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    scores = {'Asha': 80}
    scores.update({'Ravi': 60})
    print(list(scores.keys()), list(scores.values()), list(scores.items()))
    print(scores.get('Nair', 'Absent'))

# Verified sample output:
# ['Asha', 'Ravi'] [80, 60] [('Asha', 80), ('Ravi', 60)]
# Absent
# Important functions:
# For dictionaries, get(key, default) uses the default when key is absent.
