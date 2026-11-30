"""Summarize stock by merging deliveries and sales, flagging any sale that exceeds availability.

Concepts: Expected Exam Questions.
Difficulty: Basic.
"""


if __name__ == "__main__":
    stock = {'pen': 10, 'book': 5}
    for name, quantity in [('pen', 4), ('folder', 3)]:
        stock[name] = stock.get(name, 0) + quantity
    for name, quantity in [('pen', 6), ('book', 7), ('folder', 1)]:
        if stock.get(name, 0) >= quantity:
            stock[name] -= quantity
        else:
            print('Rejected:', name, quantity)
    print(stock)

# Verified sample output:
# Rejected: book 7
# {'pen': 8, 'book': 5, 'folder': 2}
# Important functions:
# For dictionaries, get(key, default) uses the default when key is absent.
