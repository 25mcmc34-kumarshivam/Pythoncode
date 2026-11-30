"""Count lines, words and characters and make a searchable copy.

Concepts: TXT.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    import shutil

    source = Path(__file__).resolve().parents[2] / 'datasets' / 'lab_report.txt'
    with TemporaryDirectory() as directory:
        target = Path(directory) / 'notes.txt'
        shutil.copyfile(source, target)
        content = target.read_text(encoding='utf-8')
        print(len(content.splitlines()), len(content.split()), len(content))
        print([line for line in content.splitlines() if 'python' in line.lower()])

# Verified sample output:
# 1 25 164
# ['Python students solve practical problems. The lab uses Python for file work. Students use Python to solve practical problems, and the students share their results.']
# Important functions:
# read_text(encoding=...) loads the whole file into a string.
# With strings, split() without an argument collapses runs of whitespace.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
