"""Read employee records from JSON, extract employees earning above a threshold, handle missing keys and invalid JSON, and write the filtered list to a new JSON file. (10 marks)

Concepts: json.load(), json.dump(), exceptions, argparse
Difficulty: Examination Level
"""

import argparse
import json
from pathlib import Path


def filter_employees(source, destination, threshold):
    with source.open(encoding='utf-8') as file:
        records = json.load(file)
    if not isinstance(records, list):
        raise ValueError('Expected a list of employee records.')
    # Finish validation and filtering before opening the output file.
    selected = [record for record in records if record['salary'] > threshold]
    with destination.open('w', encoding='utf-8') as file:
        json.dump(selected, file, indent=2)
    return len(selected)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path(__file__).with_name('employees.json'))
    parser.add_argument('--destination', type=Path, default=Path('filtered_employees.json'))
    parser.add_argument('--threshold', type=float, default=70000)
    args = parser.parse_args()
    try:
        count = filter_employees(args.source, args.destination, args.threshold)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f'Could not filter employees: {error}\n')
    print(f'Wrote {count} employee(s).')

# Expected output:
# Wrote 1 employee(s). John Doe is the selected employee at the default threshold.
# Explanation:
# json.load() parses a file handle and can raise JSONDecodeError, a subclass of ValueError. Use > because the paper says above the threshold.
