"""Build the Markdown checklist from the numbered practice programs."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    lines = ['# Practice checklist', '']
    for folder in sorted(ROOT.iterdir()):
        if not folder.is_dir() or not re.match(r'^\d\d_', folder.name):
            continue
        label = folder.name[3:].replace('_', ' ')
        lines.extend([f'## [{label}]({folder.name}/README.md)', ''])
        for path in sorted(folder.rglob('*.py')):
            title = path.read_text(encoding='utf-8').splitlines()[0].removeprefix('"""')
            lines.append(f'- [ ] [{title}]({path.relative_to(ROOT).as_posix()})')
        lines.append('')
    (ROOT / 'CHECKLIST.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    main()
