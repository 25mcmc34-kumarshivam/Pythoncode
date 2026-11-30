"""Select high earners from a workbook and verify one cell after exporting.

Concepts: Excel.
Difficulty: Intermediate.
"""


if __name__ == "__main__":
    from pathlib import Path
    from tempfile import TemporaryDirectory
    from openpyxl import load_workbook
    import pandas as pd

    source = Path(__file__).resolve().parents[2] / 'datasets' / 'employees.xlsx'
    frame = pd.read_excel(source, sheet_name='Employees', usecols=['Name', 'Salary'])
    with TemporaryDirectory() as directory:
        target = Path(directory) / 'selected.xlsx'
        frame.loc[frame['Salary'] > 12000].to_excel(target, index=False, sheet_name='Selected')
        workbook = load_workbook(target)
        sheet = workbook['Selected']
        print(sheet['A2'].value, sheet.cell(row=2, column=2).value)
        sheet['B2'] = 15500
        workbook.save(target)
        workbook.close()
        print(pd.read_excel(target))

# Verified sample output:
# Nair 15000
#     Name  Salary
# 0   Nair   15500
# 1  Patel   17000
# Important functions:
# read_excel(path, sheet_name=..., usecols=...) chooses a workbook sheet and columns.
# Common mistake:
# Resolve bundled input from the script path. Open a separate output file when preserving the sample input.
