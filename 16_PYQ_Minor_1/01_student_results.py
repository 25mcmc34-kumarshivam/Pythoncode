"""Process student records (name, marks1, marks2, marks3) and map each name to Pass or Fail using the minimum passing mark in each course. (5 marks)

Concepts: Functions, dictionaries, all()
Difficulty: Examination Level
"""

def results(records, minimums):
    return {
        name: 'Pass' if all(mark >= limit for mark, limit in zip(marks, minimums)) else 'Fail'
        for name, *marks in records
    }


if __name__ == '__main__':
    # The paper does not specify cutoffs. Use 40 in each course for this example.
    print(results([('Asha', 40, 55, 80), ('Ravi', 39, 90, 90)], (40, 40, 40)))

# Expected output:
# {'Asha': 'Pass', 'Ravi': 'Fail'}
# Explanation:
# zip() pairs each mark with its cutoff. all() requires every comparison to pass. Averaging marks would allow a failing course to slip through.
