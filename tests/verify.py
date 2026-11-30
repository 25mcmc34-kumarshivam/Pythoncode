"""Run CA518 examples, check key outputs, and record the results."""

from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
SAMPLE_INPUTS = {
    '01_read_an_age_and_print_the_age_next.py': '20\n',
    '02_word_frequencies.py': 'Python, python! is fun.\n',
}
EXPECTED = {
    '01_read_an_age_and_print_the_age_next.py': 'Next year: 21',
    '01_student_results.py': "'Asha': 'Pass', 'Ravi': 'Fail'",
    '02_word_frequencies.py': 'python 2',
    '04_employee_json.py': 'Wrote 1 employee(s).',
    '02_linear_equations.py': 'Determinant: -1\nNon-singular\nx, y, z: [ 2.  3. -1.]\nVerified: True',
    '03_employee_dataframe.py': 'Patel',
}


def run_example(path, temporary):
    working_dir = temporary / ('-'.join(path.relative_to(ROOT).parts))
    working_dir.mkdir()
    original_cwd = Path.cwd()
    original_argv = sys.argv
    original_stdin = sys.stdin
    output = StringIO()
    errors = StringIO()
    exit_code = 0
    try:
        os.chdir(working_dir)
        sys.argv = [str(path)]
        sys.stdin = StringIO(SAMPLE_INPUTS.get(path.name, ''))
        code = compile(path.read_bytes(), str(path), 'exec')
        with redirect_stdout(output), redirect_stderr(errors):
            exec(code, {'__name__': '__main__', '__file__': str(path)})
    except SystemExit as error:
        exit_code = error.code
    except Exception:
        import traceback
        return path, output.getvalue(), traceback.format_exc()
    finally:
        sys.stdin = original_stdin
        sys.argv = original_argv
        os.chdir(original_cwd)
    stdout = output.getvalue()
    if exit_code:
        return path, stdout, errors.getvalue() or f'Exited with {exit_code}.'
    expected = EXPECTED.get(path.name)
    if expected and expected not in stdout:
        return path, stdout, f'Expected output fragment: {expected}'
    if path.name == '04_employee_json.py':
        selected = json.loads((working_dir / 'filtered_employees.json').read_text(encoding='utf-8'))
        if [record['id'] for record in selected] != [1]:
            return path, stdout, 'The output file did not contain only employee 1.'
    return path, stdout, ''


def broken_links():
    files = list(ROOT.glob('*.md'))
    for folder in ROOT.iterdir():
        if folder.is_dir() and re.match(r'^\d\d_', folder.name):
            files.extend(folder.rglob('*.md'))
    broken = []
    for path in files:
        for target in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
            target = target.split('#', 1)[0]
            if target and '://' not in target and not (path.parent / unquote(target)).exists():
                broken.append(f'{path.relative_to(ROOT)} -> {target}')
    return broken


def main():
    paths = sorted(
        path for folder in ROOT.iterdir() if folder.is_dir() and re.match(r'^\d\d_', folder.name)
        for path in folder.rglob('*.py')
    )
    counts = Counter(path.relative_to(ROOT).parts[0] for path in paths)
    local_nltk = ROOT / '.venv' / 'nltk_data'
    if local_nltk.is_dir():
        os.environ.setdefault('NLTK_DATA', str(local_nltk))
    with TemporaryDirectory() as temporary:
        results = [run_example(path, Path(temporary)) for path in paths]
    failed = [(path, error) for path, _, error in results if error]
    links = broken_links()
    report = ROOT / 'reports' / 'TEST_REPORT.md'
    report.parent.mkdir(exist_ok=True)
    lines = [
        '# Test report', '',
        f'- Python {sys.version.split()[0]} (virtual environment: {sys.prefix != sys.base_prefix}).',
        f'- {len(paths)} teaching and exam scripts syntax-checked and run as main programs with isolated input and working directories.',
        f'- {len(paths) - len(failed)} passed and {len(failed)} failed.',
        f'- {len(links)} broken local Markdown links.',
        '- Checks include sample input, key output fragments and the filtered JSON contents.',
        '- NLTK setup and binary dataset generation are setup commands run separately.', '',
        '| Topic | Programs |', '| --- | ---: |',
        *(f'| {name} | {count} |' for name, count in sorted(counts.items())), '',
    ]
    for path, error in failed:
        lines.extend([f'## {path.relative_to(ROOT)}', '', '```text', error.strip(), '```', ''])
    lines.extend(f'- {link}' for link in links)
    report.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    output = {path.relative_to(ROOT).as_posix(): stdout for path, stdout, error in results if not error}
    output_path = ROOT / '.venv' / 'example_outputs.json'
    output_path.parent.mkdir(exist_ok=True)
    output_path.write_text(json.dumps(output, ensure_ascii=False), encoding='utf-8')
    print(report.read_text(encoding='utf-8'))
    return int(bool(failed or links))


if __name__ == '__main__':
    raise SystemExit(main())
