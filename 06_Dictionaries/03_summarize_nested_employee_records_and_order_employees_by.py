"""Summarize nested employee records and order employees by pay.

Concepts: Dictionaries.
Difficulty: Basic to Intermediate.
"""


if __name__ == "__main__":
    data = {'Asha': {'salary': 25000}, 'Ravi': {'salary': 20000}}
    pay = {name: row['salary'] for name, row in data.items()}
    print(sorted(pay.items(), key=lambda row: -row[1]))

# Verified sample output:
# [('Asha', 25000), ('Ravi', 20000)]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
