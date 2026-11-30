"""Build the self-contained study index from verified program output."""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def main():
    results = json.loads((ROOT / '.venv' / 'example_outputs.json').read_text(encoding='utf-8'))
    entries = []
    for path, output in results.items():
        parts = Path(path).parts
        topic = re.sub(r'^\d+_', '', parts[0]).replace('_', ' ')
        source = (ROOT / path).read_text(encoding='utf-8').split('\n# Verified sample output:\n', 1)[0]
        title = source.splitlines()[0].removeprefix('"""')
        entries.append({'topic': topic, 'title': title, 'path': path, 'source': source, 'output': output})
    payload = json.dumps(entries, ensure_ascii=False).replace('<', r'\u003c')
    template = (ROOT / 'tools' / 'study_index.html').read_text(encoding='utf-8')
    (ROOT / 'index.html').write_text(template.replace('@@PAYLOAD@@', payload), encoding='utf-8')
    print(f'Built offline index with {len(entries)} exercises.')


if __name__ == '__main__':
    main()
