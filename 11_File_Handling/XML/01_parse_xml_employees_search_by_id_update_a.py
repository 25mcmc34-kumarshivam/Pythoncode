"""Parse XML employees, search by ID, update a salary and write a new XML file.

Concepts: XML.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    import xml.etree.ElementTree as ET

    source = Path(__file__).resolve().parents[2] / 'datasets' / 'employees.xml'
    tree = ET.parse(source)
    root = tree.getroot()
    print([node.text for node in root.iter('name')])
    print([node.get('id') for node in root.findall('employee')])
    record = root.find("employee[@id='20']")
    record.find('salary').text = '13000'
    with TemporaryDirectory() as directory:
        target = Path(directory) / 'updated.xml'
        tree.write(target, encoding='utf-8', xml_declaration=True)
        parsed = ET.fromstring(target.read_text(encoding='utf-8'))
        print(parsed.findtext("employee[@id='20']/salary"))

# Verified sample output:
# ['Sharma', 'Reddy']
# ['10', '20']
# 13000
# Important functions:
# For dictionaries, get(key, default) uses the default when key is absent.
# read_text(encoding=...) loads the whole file into a string.
# findall(pattern, text) returns non-overlapping matches. Capturing groups change the returned values.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
