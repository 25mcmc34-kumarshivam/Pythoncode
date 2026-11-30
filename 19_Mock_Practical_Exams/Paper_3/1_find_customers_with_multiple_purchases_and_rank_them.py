"""Find customers with multiple purchases and rank them by total spending.

Concepts: Expected Exam Questions.
Difficulty: Examination Level.
"""


if __name__ == "__main__":
    orders = [('Asha', 80), ('Ravi', 60), ('Asha', 45), ('Nair', 100)]
    totals = {}
    counts = {}
    for name, amount in orders:
        totals[name] = totals.get(name, 0) + amount
        counts[name] = counts.get(name, 0) + 1
    print(sorted(((name, amount) for name, amount in totals.items() if counts[name] > 1), key=lambda item: -item[1]))

# Verified sample output:
# [('Asha', 125)]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# For dictionaries, get(key, default) uses the default when key is absent.
