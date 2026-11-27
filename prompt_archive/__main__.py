"""Archive tracked upstream prompt sources without executing upstream code."""
from __future__ import annotations

import argparse
import hashlib
import fnmatch
import json
import os
import posixpath
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import quote

from .manifest import dump_manifest, load_manifest


ROOT = Path(__file__).resolve().parent.parent
CANDIDATE = re.compile(r'(?:prompt|instruction|system|skill|tool)', re.I)
TEXT_SUFFIXES = {'.md', '.mdx', '.txt', '.hbs', '.jinja', '.j2', '.ts', '.tsx', '.js', '.rs', '.json', '.yaml', '.yml', '.toml', '.py'}


class ArchiveError(Exception):
    pass


def run(*args: str, cwd: Path | None = None) -> str:
    try:
        p = subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except (OSError, subprocess.CalledProcessError) as exc:
        detail = exc.stderr.decode('utf-8', 'replace').strip() if isinstance(exc, subprocess.CalledProcessError) else str(exc)
        raise ArchiveError(f"{' '.join(args)}: {detail}") from exc
    return p.stdout.decode('utf-8', 'strict').strip()


def glob_regex(pattern: str) -> re.Pattern[str]:
    """Git paths use /; **/ matches zero or more path components."""
    i, result = 0, '^'
    while i < len(pattern):
        char = pattern[i]
        if char == '*':
            if i + 1 < len(pattern) and pattern[i + 1] == '*':
                i += 2
                if i < len(pattern) and pattern[i] == '/':
                    result += '(?:.*/)?'
                    i += 1
                else:
                    result += '.*'
                continue
            result += '[^/]*'
        elif char == '?':
            result += '[^/]'
        elif char == '[' and ']' in pattern[i + 1:]:
            end = pattern.index(']', i + 1)
            result += fnmatch.translate(pattern[i:end + 1])[:-2]
            i = end
        else:
            result += re.escape(char)
        i += 1
    return re.compile(result + '$')


def load_sources(config_dir: Path) -> list[dict]:
    sources = []
    for path in sorted(config_dir.glob('sources-*.json')):
        try:
            data = json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError) as exc:
            raise ArchiveError(f'{path}: {exc}') from exc
        if not isinstance(data, list):
            raise ArchiveError(f'{path}: expected an array')
        sources.extend(data)
    if not sources:
        raise ArchiveError(f'{config_dir}: no source configurations')
    ids, locals_ = set(), set()
    for s in sources:
        for field in ('id', 'vendor', 'repo', 'local', 'kind', 'license', 'rules'):
            if not s.get(field):
                raise ArchiveError(f'{s.get("id", "unknown")}: missing {field}')
        for field in ('id', 'vendor', 'local'):
            allowed = r'[A-Za-z0-9][A-Za-z0-9 ._-]*' if field == 'vendor' else r'[A-Za-z0-9][A-Za-z0-9._-]*'
            if not re.fullmatch(allowed, s[field]) or s[field] in ('.', '..'):
                raise ArchiveError(f'{s["id"]}: invalid {field}')
        if not s['repo'].startswith('https://github.com/') or s['kind'] not in ('official', 'third-party'):
            raise ArchiveError(f'{s["id"]}: invalid repo or kind')
        if s['id'] in ids or s['local'] in locals_:
            raise ArchiveError(f'{s["id"]}: duplicate source id or local path')
        ids.add(s['id']); locals_.add(s['local'])
        for rule in s['rules']:
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', rule.get('category', '')) or not rule.get('patterns') or not rule.get('classification') or not rule.get('description'):
                raise ArchiveError(f'{s["id"]}: invalid rule {rule}')
            for pattern in rule['patterns']:
                if pattern.startswith('/') or '..' in PurePosixPath(pattern).parts:
                    raise ArchiveError(f'{s["id"]}: invalid pattern {pattern}')
    return sources


def tree(repo: Path, commit: str) -> dict[str, tuple[str, str]]:
    raw = subprocess.run(['git', '-C', str(repo), 'ls-tree', '-rz', '--full-tree', commit], check=True, stdout=subprocess.PIPE).stdout
    result = {}
    for item in raw.split(b'\0'):
        if not item:
            continue
        header, path_bytes = item.split(b'\t', 1)
        mode, typ, oid = header.decode('ascii').split()
        path = path_bytes.decode('utf-8', 'strict')
        if typ == 'blob':
            result[path] = (mode, oid)
    return result


class Blobs:
    def __init__(self, repo: Path):
        self.process = subprocess.Popen(['git', '-C', str(repo), 'cat-file', '--batch'], stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def get(self, oid: str) -> bytes:
        assert self.process.stdin and self.process.stdout
        self.process.stdin.write((oid + '\n').encode('ascii'))
        self.process.stdin.flush()
        header = self.process.stdout.readline().decode('ascii').strip().split()
        if len(header) != 3 or header[1] != 'blob':
            raise ArchiveError(f'cannot read blob {oid}: {header}')
        size = int(header[2])
        data = self.process.stdout.read(size)
        if len(data) != size or self.process.stdout.read(1) != b'\n':
            raise ArchiveError(f'truncated blob {oid}')
        return data

    def close(self):
        if self.process.stdin:
            self.process.stdin.close()
        if self.process.stdout:
            self.process.stdout.close()
        self.process.wait()


def collect(source: dict, repo: Path, stage: Path) -> dict:
    """Extract prompt text only. Upstream implementation files are never copied."""
    from . import markdown_a, markdown_b, markdown_c, markdown_tools, group_tools
    from . import assembled_a, assembled_b, assembled_c, merge_system

    label = source['id']
    commit = 'unresolved'
    blobs = None
    try:
        commit = run('git', '-C', str(repo), 'rev-parse', 'HEAD^{commit}')
        origin = run('git', '-C', str(repo), 'remote', 'get-url', 'origin')
        def normalized_origin(url: str) -> str:
            url = url.removeprefix('https://github.com/').removeprefix('git@github.com:')
            return url.removesuffix('.git').rstrip('/').lower()
        if normalized_origin(origin) != normalized_origin(source['repo']):
            raise ArchiveError(f'origin URL does not match configured source: {origin}')
        try:
            branch = run('git', '-C', str(repo), 'symbolic-ref', '--short', 'refs/remotes/origin/HEAD').removeprefix('origin/')
        except ArchiveError:
            branch = None
        checked_out_branch = run('git', '-C', str(repo), 'branch', '--show-current') or None
        files = tree(repo, commit)
        rule_counts = []
        tool_sources: set[str] = set()
        for rule in source['rules']:
            rule_matches = set()
            for pattern in rule['patterns']:
                matcher = glob_regex(pattern)
                hits = sorted(p for p in files if matcher.fullmatch(p))
                if not hits and rule.get('required', False):
                    raise ArchiveError(f'required pattern has no tracked files: {pattern}')
                rule_matches.update(hits)
            rule_counts.append({'category': rule['category'], 'patterns': rule['patterns'], 'count': len(rule_matches)})
            if rule['category'] == 'tool-definitions':
                tool_sources.update(rule_matches)

        blobs = Blobs(repo)
        def read_source(path: str) -> bytes | None:
            if path not in files:
                return None
            resolved = path
            seen = set()
            while files[resolved][0] == '120000':
                if resolved in seen:
                    raise ArchiveError(f'symlink cycle at {path}')
                seen.add(resolved)
                link = blobs.get(files[resolved][1]).decode('utf-8', 'strict')
                if link.startswith('/'):
                    raise ArchiveError(f'absolute symlink at {resolved}')
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(resolved), link))
                if resolved == '..' or resolved.startswith('../') or resolved not in files:
                    raise ArchiveError(f'unsafe or unresolved symlink at {path}: {link}')
            if files[resolved][0] not in ('100644', '100755'):
                raise ArchiveError(f'unsupported file mode at {resolved}')
            return blobs.get(files[resolved][1])

        adapters = {'codex': markdown_a, 'zcode': markdown_a, 'gemini-cli': markdown_a, 'kimi-code': markdown_a,
                    'qwen-code': markdown_b, 'deepseek-harness': markdown_b, 'grok-build': markdown_b, 'mimo-code': markdown_b,
                    'minimax-code': markdown_c, 'step-code': markdown_c, 'system-prompts-leaks': markdown_c,
                    'claude-code-system-prompts': markdown_c}
        if label not in adapters:
            raise ArchiveError('no Markdown extractor configured')
        records = adapters[label].extract(label, read_source, sorted(files))
        for record in records:
            name = record.get('name', '')
            if record.get('category') == 'system-prompts' and (
                (label == 'codex' and name.startswith('bundled-') and name.endswith('-base-instructions')) or
                (label == 'gemini-cli' and name.startswith('fixture-') and name.endswith('-system-instructions'))
            ):
                record['category'] = 'assembled-system-prompts'
        records.extend(markdown_tools.extract(read_source, sorted(tool_sources)))
        records = group_tools.group(records, label, read_source)
        for assembler in (assembled_a, assembled_b, assembled_c):
            records.extend(assembler.extract(label, read_source, sorted(files)))
        records = merge_system.consolidate(label, source['kind'], records)
        if not records:
            raise ArchiveError('extractor returned no prompt text')
        if source['kind'] == 'official':
            categories = {record.get('category') for record in records}
            if not ({'system-prompts', 'assembled-system-prompts'} & categories) or 'tools' not in categories:
                raise ArchiveError(f'missing required prompt categories: {categories}')
        entries = []
        used_paths = set()
        used_sources = set()
        for record in records:
            category = record.get('category', '')
            name = record.get('name', '')
            text = record.get('text')
            path = record.get('source_path', '')
            if (not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', category) or
                    not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', name) or
                    not isinstance(text, str) or not text.strip() or path not in files):
                raise ArchiveError(f'invalid extracted prompt record: {category}/{name} from {path}')
            output_path = Path(source['vendor']) / label / category / (name + '.md')
            if output_path in used_paths:
                raise ArchiveError(f'duplicate Markdown output: {output_path}')
            used_paths.add(output_path)
            used_sources.add(path)
            used_sources.update(item for item in record.get('evidence_paths', []) if item in files)
            content = text.encode('utf-8')
            output = stage / output_path
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_bytes(content)
            url = f"{source['repo'].removesuffix('.git')}/blob/{commit}/{quote(path, safe='/')}"
            entries.append({'path': output_path.as_posix(), 'category': category, 'source_path': path,
                            'source_url': url, 'sha256': hashlib.sha256(content).hexdigest(), 'bytes': len(content),
                            **{key: value for key, value in record.items() if key not in ('text', 'name', 'category', 'source_path')}})
        roots = source.get('candidate_roots', [])
        candidates = sorted(p for p in files if p not in used_sources and
                            any(p == root.rstrip('/') or p.startswith(root.rstrip('/') + '/') for root in roots) and
                            Path(p).suffix.lower() in TEXT_SUFFIXES and CANDIDATE.search(p))
        return {'id': label, 'vendor': source['vendor'], 'repo': source['repo'], 'kind': source['kind'],
                'license': source['license'], 'commit': commit, 'default_branch': branch,
                'checked_out_branch': checked_out_branch, 'method': 'static extraction from tracked Git commit into Markdown',
                'notes': source.get('notes', []), 'rules': rule_counts,
                'unclassified_candidates': candidates, 'files': entries}
    except (ArchiveError, OSError, subprocess.CalledProcessError, UnicodeError, ValueError) as exc:
        raise ArchiveError(f'{label} ({repo}, commit {commit}): {exc}') from exc
    finally:
        if blobs is not None:
            blobs.close()


def replace_tree(staged: Path, target: Path):
    # Keep the previous complete archive until all sources and checks have succeeded.
    backup = staged.parent / 'previous'
    if target.is_symlink() or (target.exists() and not target.is_dir()):
        raise ArchiveError(f'output is not a directory: {target}')
    had_previous = target.exists()
    if had_previous:
        target.rename(backup)
    try:
        staged.rename(target)
    except BaseException:
        if had_previous:
            backup.rename(target)
        raise


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--sources-dir', type=Path, help='directory containing existing upstream clones')
    mode.add_argument('--clone', action='store_true', help='shallow-clone each configured default branch')
    parser.add_argument('--config-dir', type=Path, default=ROOT / 'config')
    parser.add_argument('--output', type=Path, default=ROOT / 'archive')
    args = parser.parse_args(argv)
    try:
        sources = load_sources(args.config_dir)
        if args.output.is_symlink():
            raise ArchiveError(f'output path is a symlink: {args.output}')
        target = args.output.resolve()
        source_dir = args.sources_dir.resolve() if args.sources_dir else None
        if (target == Path(target.anchor) or target == ROOT or target in ROOT.parents or
                (source_dir and (target == source_dir or target in source_dir.parents or source_dir in target.parents))):
            raise ArchiveError('unsafe output path or overlap with source repositories')
        if target.exists():
            try:
                markdown_index = target / 'INDEX.md'
                if markdown_index.is_file():
                    previous = load_manifest(markdown_index.read_text(encoding='utf-8'))
                else:
                    # One-time upgrade from the previous JSON archive format.
                    previous = json.loads((target / 'index.json').read_text(encoding='utf-8'))
                    if previous.get('format_version') != 1 or not isinstance(previous.get('sources'), list):
                        raise ValueError('invalid legacy archive manifest')
            except (OSError, ValueError, AttributeError) as exc:
                raise ArchiveError(f'refusing to replace non-archive directory: {target}: {exc}') from exc
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix='.prompt-archive-', dir=target.parent) as tmp:
            tmp_path = Path(tmp)
            stage = tmp_path / 'archive'
            stage.mkdir()
            clones = tmp_path / 'clones'
            if args.clone:
                clones.mkdir()
            results = []
            for source in sources:
                repo = (clones if args.clone else args.sources_dir) / source['local']
                if args.clone:
                    print(f'Cloning {source["id"]}...', flush=True)
                    run('git', 'clone', '--quiet', '--depth', '1', '--no-tags', '--no-checkout', '--', source['repo'], str(repo))
                print(f'Extracting {source["id"]}...', flush=True)
                result = collect(source, repo, stage)
                results.append(result)
                print(f'  {len(result["files"])} files, {len(result["unclassified_candidates"])} unclassified candidates', flush=True)
            manifest = {'format_version': 1, 'sources': results}
            (stage / 'INDEX.md').write_text(dump_manifest(manifest), encoding='utf-8')
            summary = ['# 提示词索引', '', '各文件保存提取出的提示词或技能文本；具体来源、条件和待检查项见 [INDEX.md](INDEX.md)。', '']
            for result in results:
                source_dir = stage / result['vendor'] / result['id']
                catalog = [f'# {result["vendor"]} / {result["id"]}', '',
                           f'来源：[{result["repo"]}]({result["repo"]})，提交：`{result["commit"]}`。',
                           '', f'类型：{result["kind"]}；许可声明：{result["license"]}', '']
                if result['unclassified_candidates']:
                    catalog.extend([f"[待核对的候选来源（{len(result['unclassified_candidates'])}）](UNCLASSIFIED.md)", ''])
                    pending = ['# 待核对的候选来源', '', '这些文件仅按路径启发式发现，尚未确认包含提示词。', '']
                    for path in result['unclassified_candidates']:
                        href = f"{result['repo'].removesuffix('.git')}/blob/{result['commit']}/{quote(path, safe='/')}"
                        pending.append(f'- [{path}]({href})')
                    (source_dir / 'UNCLASSIFIED.md').write_text('\n'.join(pending) + '\n', encoding='utf-8')
                priority = {'system-prompts': 0, 'tools': 1, 'skills': 2, 'other-prompts': 3}
                categories = sorted({entry['category'] for entry in result['files']}, key=lambda name: (priority.get(name, 10), name))
                for category in categories:
                    catalog.extend([f'## {category}', ''])
                    for entry in (item for item in result['files'] if item['category'] == category):
                        name = Path(entry['path']).name
                        relative = quote(category + '/' + name, safe='/')
                        note = ' '.join(str(entry.get('description', '')).split())
                        model = f" · 模型：`{entry['model']}`" if entry.get('model') else ''
                        catalog.append(f'- [{name}]({relative}){model} · [来源]({entry["source_url"]}) · {note}')
                        for evidence in entry.get('evidence_paths', []):
                            evidence_url = f"{result['repo'].removesuffix('.git')}/blob/{result['commit']}/{quote(evidence, safe='/')}"
                            catalog.append(f'  - [调用链证据：{evidence}]({evidence_url})')
                    catalog.append('')
                (source_dir / 'README.md').write_text('\n'.join(catalog) + '\n', encoding='utf-8')
                link = quote(f'{result["vendor"]}/{result["id"]}/README.md', safe='/')
                summary.append(f'- [{result["vendor"]} / {result["id"]}]({link}) ({result["kind"]})：`{result["commit"]}`；{len(result["files"])} 个 Markdown 文件，{len(result["unclassified_candidates"])} 个待检查候选。')
            (stage / 'README.md').write_text('\n'.join(summary) + '\n', encoding='utf-8')
            replace_tree(stage, target)
        print(f'Archive written to {target}')
        return 0
    except (ArchiveError, OSError, subprocess.CalledProcessError, UnicodeError, ValueError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
