"""Write a review summary for the fully generated archive."""
from pathlib import Path
import json
import subprocess
import sys

from prompt_archive.manifest import load_manifest

index = load_manifest(Path('archive/INDEX.md').read_text(encoding='utf-8'))
old_result = subprocess.run(
    ['git', 'show', 'HEAD:archive/INDEX.md'], text=True, capture_output=True, check=False,
)
try:
    old = {s['id']: s for s in load_manifest(old_result.stdout)['sources']} if old_result.returncode == 0 else {}
except (ValueError, KeyError, TypeError):
    old = {}
lines = [
    'Automated update of upstream prompt sources. Per-file provenance is in `archive/INDEX.md` and each source index.',
    '',
    '| Source | Previous → current commit | Files | Unclassified candidates |',
    '| --- | --- | ---: | ---: |',
]
for source in index['sources']:
    previous = old.get(source['id'], {}).get('commit', 'new')
    current = source['commit']
    change = f'`{current}`' if previous == current else f'`{previous}` → `{current}`'
    lines.append(f"| {source['id']} | {change} | {len(source['files'])} | {len(source['unclassified_candidates'])} |")
stat = subprocess.run(['git', 'diff', '--stat', '--', 'archive'], check=True, text=True, capture_output=True).stdout.strip()
lines.extend(['', 'Unclassified candidates require review; see each source in the index. Third-party text retains its separate attribution.', '', '<details><summary>Tracked changes</summary>', '', '```', stat or 'No tracked-file changes (new files may be present).', '```', '</details>', ''])
Path(sys.argv[1]).write_text('\n'.join(lines), encoding='utf-8')
