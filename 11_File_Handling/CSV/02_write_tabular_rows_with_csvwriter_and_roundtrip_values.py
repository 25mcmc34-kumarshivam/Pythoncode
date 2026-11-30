"""Write tabular rows with csv.writer and round-trip values containing commas.

Concepts: CSV.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    import csv
    from io import StringIO

    buffer = StringIO(newline='')
    writer = csv.writer(buffer)
    writer.writerow(['Name', 'Note'])
    writer.writerows([['Ravi', 'Check, then approve'], ['Asha', 'Approved']])
    buffer.seek(0)
    print(list(csv.reader(buffer)))

# Verified sample output:
# [['Name', 'Note'], ['Ravi', 'Check, then approve'], ['Asha', 'Approved']]
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
