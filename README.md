# Pythoncode

Self-contained practice for University of Hyderabad CA518 Python Programming Lab, Units I–IV.

## Start with the exam papers

Read the [one-day study plan](STUDY_PLAN.md), solve both minors and check your progress in the [checklist](CHECKLIST.md). The [offline index](index.html) contains searchable code and captured sample output. Download or clone the repository and open the HTML file in your browser.

## Run the examples on Windows

1. Install Python 3 and VS Code with the Python extension. Confirm that `python --version` works in a PowerShell terminal.
2. Open this folder in VS Code. Run these commands from the project root.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe setup_nltk.py
.\.venv\Scripts\python.exe tests\verify.py
```

3. Use **Python: Select Interpreter** in the command palette and choose the Python executable under `.venv\Scripts`. Open a numbered solution and run it, or pass its relative path to that executable. The [dataset notes](datasets/README.md) explain the provided inputs.

## Topic index

- [Python Basics](01_Python_Basics/README.md)
- [Strings](02_Strings/README.md)
- [Lists](03_Lists/README.md)
- [Tuples](04_Tuples/README.md)
- [Sets](05_Sets/README.md)
- [Dictionaries](06_Dictionaries/README.md)
- [Conditions and Loops](07_Conditions_and_Loops/README.md)
- [Functions](08_Functions/README.md)
- [Advanced Python](09_Advanced_Python/README.md)
- [Exception Handling](10_Exception_Handling/README.md)
- [File Handling](11_File_Handling/README.md)
- [Regular Expressions](12_Regular_Expressions/README.md)
- [NLTK](13_NLTK/README.md)
- [NumPy](14_NumPy/README.md)
- [Pandas](15_Pandas/README.md)
- [PYQ Minor 1](16_PYQ_Minor_1/README.md)
- [PYQ Minor 2](17_PYQ_Minor_2/README.md)
- [Expected Exam Questions](18_Expected_Exam_Questions/README.md)
- [Mock Practical Exams](19_Mock_Practical_Exams/README.md)

- [Syllabus coverage](SYLLABUS_COVERAGE.md)
- [Syntax cheatsheet](CHEAT_SHEET.md)
- [Test report](reports/TEST_REPORT.md)

## Verification

After editing examples, run the Python verifier, then run `python tools/build_index.py` to rebuild the offline index from captured outputs. If Node.js is installed, run `node tests/verify_index.cjs` to check the index JavaScript.
