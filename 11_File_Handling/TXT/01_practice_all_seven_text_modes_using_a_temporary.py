"""Practice all seven text modes using a temporary copy of the lab report.

Concepts: TXT.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory

    source = Path(__file__).resolve().parents[2] / 'datasets' / 'lab_report.txt'
    with TemporaryDirectory() as directory:
        path = Path(directory) / 'notes.txt'
        with path.open('x', encoding='utf-8') as file:
            file.write(source.read_text(encoding='utf-8'))
        with path.open('a', encoding='utf-8') as file:
            file.writelines(['Second line', chr(10)])
        with path.open('r', encoding='utf-8') as file:
            print(file.readline().strip(), file.tell())
            print(len(file.readlines()))
            file.seek(0)
            print(len(file.read().split()))
        with path.open('r+', encoding='utf-8') as file:
            content = file.read().replace('Python', 'PYTHON')
            file.seek(0)
            file.write(content)
            file.truncate()
        with path.open('a+', encoding='utf-8') as file:
            file.seek(0)
            for line in file:
                print(line.strip())
        with path.open('w+', encoding='utf-8') as file:
            file.write('Replaced contents')
            file.seek(0)
            print(file.read())
        with path.open('w', encoding='utf-8') as file:
            file.write('Fresh contents')
        print(path.read_text(encoding='utf-8'))

# Verified sample output:
# Python students solve practical problems. The lab uses Python for file work. Students use Python to solve practical problems, and the students share their results. 165
# 1
# 27
# PYTHON students solve practical problems. The lab uses PYTHON for file work. Students use PYTHON to solve practical problems, and the students share their results.
# Second line
# Replaced contents
# Fresh contents
# Important functions:
# open(path, mode, encoding=...) returns a file handle. Use with to close it automatically.
# read_text(encoding=...) loads the whole file into a string.
# With strings, split() without an argument collapses runs of whitespace.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
