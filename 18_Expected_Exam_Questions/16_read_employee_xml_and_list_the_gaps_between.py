"""Read employee XML and list the gaps between adjacent salaries in ascending order.

Concepts: Expected Exam Questions.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    import xml.etree.ElementTree as ET
    source = Path(__file__).resolve().parents[1] / 'datasets' / 'employees.xml'
    values = sorted(int(node.text) for node in ET.parse(source).iter('salary'))
    print([right - left for left, right in zip(values, values[1:])])

# Verified sample output:
# [2000]
# Important functions:
# sorted(iterable, key=..., reverse=...) returns a new list.
# zip(first, second) pairs values and stops at the shorter input.
