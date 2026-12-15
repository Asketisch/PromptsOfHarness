"""Archive tracked upstream prompt sources without executing upstream code."""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import fnmatch
import json
import os
import posixpath
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tempfile
from urllib.parse import quote

from .manifest import dump_manifest, load_manifest


ROOT = Path(__file__).resolve().parent.parent
CANDIDATE = re.compile(r'(?:prompt|instruction|system|skill|tool|subagent|agent)', re.I)
TEXT_SUFFIXES = {'.md', '.mdx', '.txt', '.hbs', '.jinja', '.j2', '.ts', '.tsx', '.js', '.rs', '.json', '.yaml', '.yml', '.toml', '.py'}
SKILL_ALLOWED_SUFFIXES = {
    '.md', '.mdx', '.txt', '.py', '.sh', '.ps1', '.js', '.cjs', '.mjs', '.ts', '.tsx', '.d.ts',
    '.yaml', '.yml', '.json', '.html', '.css', '.xml', '.xsd', '.dot', '.tex', '.csv',
    '.cs', '.csproj', '.slnx', '.swift', '.svg', '.png', '.jpg', '.jpeg', '.gif', '.webp', '.woff2',
}
SUBAGENT_EXCLUDED_SYSTEM_PREFIXES = (
    'packages/local-runtime-v2/assets/agents/explore/',
    'packages/local-runtime-v2/assets/agents/worker/',
    'packages/local-runtime-v2/assets/agents/verifier/',
    'packages/local-runtime-v2/assets/agents/mavis/PERSONA',
    'packages/cli/src/agent/prompt/',
    'packages/agent-core-v2/src/session/agentLifecycle/profile/explore-overlay.md',
    'packages/coding-agent/examples/extensions/subagent/',
)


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
        if s.get('transport', 'git') not in ('git', 'npm'):
            raise ArchiveError(f'{s["id"]}: invalid transport')
        if s['id'] in ids or s['local'] in locals_:
            raise ArchiveError(f'{s["id"]}: duplicate source id or local path')
        ids.add(s['id']); locals_.add(s['local'])
        if not isinstance(s.get('primary', False), bool):
            raise ArchiveError(f'{s["id"]}: invalid primary flag')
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


def _validate_rel_parts(rel_path: str) -> tuple[str, ...]:
    p = PurePosixPath(rel_path)
    parts = p.parts
    if not parts or rel_path.startswith('/') or '\\' in rel_path:
        raise ArchiveError(f'unsafe relative output path: {rel_path}')
    for part in parts:
        if part in ('', '.', '..') or not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9._-]*', part):
            raise ArchiveError(f'invalid output path component `{part}` in `{rel_path}`')
    return parts


def _valid_skill_asset(rel_path: str) -> bool:
    p = PurePosixPath(rel_path)
    if rel_path.lower().endswith('.d.ts'):
        return True
    suffix = p.suffix.lower()
    if suffix:
        return suffix in SKILL_ALLOWED_SUFFIXES
    return (
        'scripts' in [x.lower() for x in p.parts[:-1]]
        or p.name in {'resolve-latest-model-info', 'LICENSE', 'NOTICE'}
    )


def _extract_source_records(label: str, kind: str, read_source, sorted_files: list[str], allow_empty: set[str]) -> list[dict]:
    from . import markdown_a, markdown_b, markdown_c, merge_system
    from . import assembled_a, assembled_b, assembled_c
    from . import assembly, leaks_splitter, skills, subagents, tool_schema

    adapters = {
        'codex': markdown_a, 'zcode': markdown_a, 'gemini-cli': markdown_a, 'kimi-code': markdown_a,
        'qwen-code': markdown_b, 'deepseek-harness': markdown_b, 'grok-build': markdown_b, 'mimo-code': markdown_b,
        'minimax-code': markdown_c, 'step-code': markdown_c, 'system-prompts-leaks': markdown_c,
    }
    if label not in adapters:
        raise ArchiveError('no Markdown extractor configured')

    records: list[dict] = []
    if label == 'system-prompts-leaks':
        leaks_recs = leaks_splitter.extract_leaks_and_piebald(label, read_source, sorted_files)
        if not leaks_recs:
            # Fallback if synthetic test patched markdown_c.extract directly
            leaks_recs = adapters[label].extract(label, read_source, sorted_files)
        records.extend(leaks_recs)
    else:
        raw_records = adapters[label].extract(label, read_source, sorted_files)
        for record in raw_records:
            name = record.get('name', '')
            if record.get('category') == 'system-prompts' and (
                (label == 'codex' and name.startswith('bundled-') and name.endswith('-base-instructions')) or
                (label == 'gemini-cli' and name.startswith('fixture-') and name.endswith('-system-instructions'))
            ):
                record['category'] = 'assembled-system-prompts'

        # Retain system/mode/assembled records (filtering out subagent & skill duplicates owned below)
        structured_tools = tool_schema.extract_tools(label, read_source, sorted_files)
        for record in raw_records:
            cat = record.get('category')
            sp = record.get('source_path', '')
            if cat in ('skills', 'agent-prompts', 'tool-guidance', 'tool-fragments', 'tool-descriptions', 'tool-parameters', 'supporting-instructions'):
                continue
            if cat == 'tools' and structured_tools:
                continue
            if sp.startswith(SUBAGENT_EXCLUDED_SYSTEM_PREFIXES) or sp == 'crates/codegen/xai-grok-agent/templates/subagent_prompt.md':
                continue
            records.append(record)

        records.extend(structured_tools)
        for assembler in (assembled_a, assembled_b, assembled_c):
            for rec in assembler.extract(label, read_source, sorted_files):
                if label == 'grok-build' and rec.get('name') == 'grok-subagent-extend':
                    continue
                records.append(rec)
        records = merge_system.consolidate(label, kind, records)

    # Specialized extractors across all harnesses (skills+scripts, subagents, MCP protocols)
    records.extend(skills.extract_skills(label, read_source, sorted_files, allow_empty_paths=allow_empty))
    records.extend(subagents.extract_subagents(label, read_source, sorted_files))
    records.extend(assembly.extract_mcp_protocols(label, read_source, sorted_files))
    return records


def _source_file_url(repo: str, commit: str, path: str, npm_pkg: str = '@anthropic-ai/claude-code') -> str:
    if commit.startswith('npm-'):
        ver = commit.split('-', 2)[1] if '-' in commit else commit
        return f'https://www.npmjs.com/package/{npm_pkg}/v/{ver}'
    return f"{repo.removesuffix('.git')}/blob/{commit}/{quote(path, safe='/')}"


def _merge_cross_source_records(existing: dict, incoming: dict) -> dict:
    """Merge colliding `(category, rel_path)` records from distinct upstream sources sharing a vendor/harness."""
    from . import tool_schema

    category = existing.get('category', '')
    rel_path = existing.get('rel_path') or f"{existing.get('name', '')}.md"
    in_repo = incoming.get('_repo', '')
    in_commit = incoming.get('_commit', '')
    in_path = incoming.get('source_path', '')
    in_id = incoming.get('_source_id', '')
    in_url = _source_file_url(in_repo, in_commit, in_path)
    extra_links = list(existing.get('extra_source_links', []))
    extra_links.append({'source_id': in_id, 'source_path': in_path, 'source_url': in_url})
    for ev in incoming.get('evidence_paths', []):
        if ev != in_path:
            extra_links.append({
                'source_id': in_id,
                'source_path': ev,
                'source_url': _source_file_url(in_repo, in_commit, ev),
            })

    if category == 'tools' and '_tool_spec' in existing and '_tool_spec' in incoming:
        merged_spec = tool_schema._merge_tool_specs([existing['_tool_spec'], incoming['_tool_spec']])[0]
        merged = tool_schema._ir_to_record(merged_spec)
        # Keep evidence_paths strictly scoped to primary repo; keep incoming paths in extra_source_links.
        merged['evidence_paths'] = list(existing.get('evidence_paths', [existing['source_path']]))
        merged['_repo'] = existing['_repo']
        merged['_commit'] = existing['_commit']
        merged['_source_id'] = existing['_source_id']
        merged['extra_source_links'] = extra_links
        return merged

    if category == 'subagents' and rel_path.endswith('/prompt.md'):
        in_text = incoming.get('text', '')
        marker = '## System Prompt'
        in_body = in_text.split(marker, 1)[1].strip() if marker in in_text else in_text.strip()
        ex_text = existing.get('text', '')
        ex_body = ex_text.split(marker, 1)[1].strip() if marker in ex_text else ex_text.strip()
        merged = dict(existing)
        if in_body and in_body != ex_body:
            merged['text'] = ex_text.rstrip() + f'\n\n## Alternative Extract (`{in_id}`)\n\n{in_body}\n'
        merged['extra_source_links'] = extra_links
        return merged

    if category == 'subagents' and rel_path.endswith('/tool-config.md'):
        merged = dict(existing)
        merged['extra_source_links'] = extra_links
        return merged

    raise ArchiveError(f'duplicate Markdown output across sources: {existing.get("_tv")}/{existing.get("_th")}/{category}/{rel_path}')


def _extract_source_bundles(source: dict, repo: Path, *, fetch_remote: bool = False) -> list[dict]:
    """Read tracked Git tree blobs (or verified npm artifacts) and group records by `(vendor, harness)`."""
    if source.get('transport', 'git') == 'npm':
        from . import claude_code_npm
        return [claude_code_npm.collect_npm_source(source, repo, fetch_remote=fetch_remote)]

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
        for rule in source['rules']:
            rule_matches = set()
            for pattern in rule['patterns']:
                matcher = glob_regex(pattern)
                hits = sorted(p for p in files if matcher.fullmatch(p))
                if not hits and rule.get('required', False):
                    raise ArchiveError(f'required pattern has no tracked files: {pattern}')
                rule_matches.update(hits)
            rule_counts.append({'category': rule['category'], 'patterns': rule['patterns'], 'count': len(rule_matches)})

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

        sorted_files = sorted(files)
        allow_empty = set(source.get('allow_empty', []))
        records = _extract_source_records(label, source['kind'], read_source, sorted_files, allow_empty)
        if not records:
            raise ArchiveError('extractor returned no prompt text')
        if source['kind'] == 'official':
            categories = {record.get('category') for record in records}
            if not ({'system-prompts', 'assembled-system-prompts'} & categories) or 'tools' not in categories:
                raise ArchiveError(f'missing required prompt categories: {categories}')

        grouped_records: dict[tuple[str, str], list[dict]] = defaultdict(list)
        used_sources: set[str] = set()
        for rec in records:
            tv = rec.get('target_vendor', source['vendor'])
            th = rec.get('target_harness', label)
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 ._-]*', tv) or tv in ('.', '..'):
                raise ArchiveError(f'invalid target vendor: {tv}')
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', th) or th in ('.', '..'):
                raise ArchiveError(f'invalid target harness: {th}')
            sp = rec.get('source_path', '')
            if sp not in files:
                rel_dbg = rec.get('rel_path') or f"{rec.get('name', '')}.md"
                raise ArchiveError(f"missing source path for {rec.get('category', '')}/{rel_dbg}: {sp}")
            used_sources.add(sp)
            used_sources.update(item for item in rec.get('evidence_paths', []) if item in files)
            rec['_repo'] = source['repo']
            rec['_commit'] = commit
            rec['_source_id'] = label
            rec['_tv'] = tv
            rec['_th'] = th
            grouped_records[(tv, th)].append(rec)

        from . import assembly as _assembly
        for _, th in grouped_records:
            spec = _assembly.HARNESS_SPECS.get(th)
            if spec:
                used_sources.update(p for p in spec.evidence_paths if p in files)

        roots = source.get('candidate_roots', [])
        candidates = sorted(
            p for p in files if p not in used_sources
            and any(p == root.rstrip('/') or p.startswith(root.rstrip('/') + '/') for root in roots)
            and Path(p).suffix.lower() in TEXT_SUFFIXES and CANDIDATE.search(p)
        )
        primary_key = (source['vendor'], label)
        bundle_keys = sorted(grouped_records.keys())
        attach_key = primary_key if primary_key in grouped_records else bundle_keys[0]

        bundles: list[dict] = []
        for tv, th in bundle_keys:
            bundles.append({
                'tv': tv,
                'th': th,
                'source_id': label,
                'repo': source['repo'],
                'kind': source['kind'],
                'license': source['license'],
                'commit': commit,
                'branch': branch,
                'checked_out_branch': checked_out_branch,
                'primary': bool(source.get('primary')),
                'notes': list(source.get('notes', [])),
                'rules': rule_counts if (tv, th) == attach_key else [],
                'unclassified_candidates': candidates if (tv, th) == attach_key else [],
                'present_files': set(files),
                'records': grouped_records[(tv, th)],
            })
        return bundles
    except (ArchiveError, OSError, subprocess.CalledProcessError, UnicodeError, ValueError) as exc:
        raise ArchiveError(f'{label} ({repo}, commit {commit}): {exc}') from exc
    finally:
        if blobs is not None:
            blobs.close()


def _merge_harness_bundles(bundles: list[dict]) -> list[dict]:
    """Combine bundles from multiple upstream repos targeting the same `(vendor, harness)`."""
    by_target: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for b in bundles:
        by_target[(b['tv'], b['th'])].append(b)

    merged: list[dict] = []
    for (tv, th), items in by_target.items():
        primaries = [b['source_id'] for b in items if b.get('primary')]
        if len(primaries) > 1:
            raise ArchiveError(f'multiple primary sources for {tv}/{th}: {", ".join(primaries)}')
        # Stable sort: an explicitly configured primary source leads the harness attribution.
        items = sorted(items, key=lambda b: not b.get('primary'))
        if len(items) == 1:
            merged.append(items[0])
            continue
        primary = dict(items[0])
        primary['notes'] = list(primary['notes'])
        primary['rules'] = list(primary['rules'])
        primary['unclassified_candidates'] = list(primary['unclassified_candidates'])
        primary['present_files'] = set(primary['present_files'])
        extra_sources: list[dict] = []

        rec_map: dict[tuple[str, str], dict] = {}
        ordered_keys: list[tuple[str, str]] = []
        for item in items:
            if item is not items[0]:
                extra_sources.append({
                    'id': item['source_id'],
                    'repo': item['repo'],
                    'commit': item['commit'],
                    'license': item['license'],
                })
                primary['notes'].extend(item['notes'])
                primary['rules'].extend(item['rules'])
                primary['unclassified_candidates'].extend(item['unclassified_candidates'])
                primary['present_files'].update(item['present_files'])
                if item['license'] not in primary['license']:
                    primary['license'] = f"{primary['license']} | {item['license']}"
            for rec in item['records']:
                key = (rec.get('category', ''), rec.get('rel_path') or f"{rec.get('name', '')}.md")
                if key not in rec_map:
                    rec_map[key] = rec
                    ordered_keys.append(key)
                else:
                    rec_map[key] = _merge_cross_source_records(rec_map[key], rec)
        primary['records'] = [rec_map[k] for k in ordered_keys]
        primary['extra_sources'] = extra_sources
        merged.append(primary)
    return merged


def _materialize_bundle(bundle: dict, stage: Path) -> dict:
    """Validate and write one harness bundle (including `assembly.md`) into `stage`."""
    from . import assembly

    tv, th = bundle['tv'], bundle['th']
    asm_doc = assembly.render_assembly_doc(
        th, tv, bundle['kind'], bundle['repo'], bundle['commit'],
        bundle['present_files'], bundle['records'],
        extra_sources=bundle.get('extra_sources'),
    )
    asm_doc.setdefault('_repo', bundle['repo'])
    asm_doc.setdefault('_commit', bundle['commit'])
    h_all = [*bundle['records'], asm_doc]
    entries: list[dict] = []
    used_paths: set[Path] = set()

    for record in h_all:
        category = record.get('category', '')
        name = record.get('name', '')
        rel_path = record.get('rel_path') or f'{name}.md'
        path = record.get('source_path', '')
        raw_bytes = record.get('content')
        text = record.get('text')
        allow_empty_rec = bool(record.get('allow_empty'))
        rec_repo = record.get('_repo', bundle['repo'])
        rec_commit = record.get('_commit', bundle['commit'])

        if category != 'root' and not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', category):
            raise ArchiveError(f'invalid extracted prompt category: {category}')
        _validate_rel_parts(rel_path)

        if category == 'skills':
            if not _valid_skill_asset(rel_path):
                raise ArchiveError(f'disallowed skill file suffix: {rel_path}')
        else:
            if not rel_path.endswith('.md'):
                raise ArchiveError(f'non-Markdown file outside skills/: {category}/{rel_path}')
            if not isinstance(text, str) or not text.strip():
                raise ArchiveError(f'invalid extracted prompt record: {category}/{rel_path} from {path}')

        if isinstance(raw_bytes, bytes):
            content = raw_bytes
        elif isinstance(text, str):
            content = text.encode('utf-8')
        else:
            raise ArchiveError(f'empty extracted record: {category}/{rel_path}')
        if not content and not allow_empty_rec:
            raise ArchiveError(f'invalid extracted prompt record: {category}/{rel_path} from {path}')

        output_path = Path(tv) / th / (rel_path if category == 'root' else f'{category}/{rel_path}')
        if output_path in used_paths:
            raise ArchiveError(f'duplicate Markdown output: {output_path}')
        used_paths.add(output_path)

        output = stage / output_path
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(content)

        url = _source_file_url(rec_repo, rec_commit, path)
        meta_extra = {
            k: v for k, v in record.items()
            if not k.startswith('_') and k not in (
                'text', 'content', 'name', 'category', 'source_path', 'rel_path',
                'target_vendor', 'target_harness', 'allow_empty',
            )
        }
        entries.append({
            'path': output_path.as_posix(),
            'category': category,
            'rel_path': rel_path,
            'source_path': path,
            'source_url': url,
            'source_repo': rec_repo,
            'source_commit': rec_commit,
            'sha256': hashlib.sha256(content).hexdigest(),
            'bytes': len(content),
            **meta_extra,
        })

    result = {
        'id': th,
        'source_id': bundle['source_id'],
        'vendor': tv,
        'repo': bundle['repo'],
        'kind': bundle['kind'],
        'license': bundle['license'],
        'commit': bundle['commit'],
        'default_branch': bundle['branch'],
        'checked_out_branch': bundle['checked_out_branch'],
        'method': 'static extraction from tracked Git commit into structured Markdown and scoped skill scripts',
        'notes': bundle['notes'],
        'rules': bundle['rules'],
        'unclassified_candidates': sorted(set(bundle['unclassified_candidates'])),
        'files': entries,
    }
    if bundle.get('extra_sources'):
        result['extra_sources'] = bundle['extra_sources']
    if bundle.get('npm_package'):
        result['npm_package'] = bundle['npm_package']
    return result


def collect(source: dict, repo: Path, stage: Path) -> list[dict]:
    """Extract structured prompt/tool/subagent/skill/MCP artifacts for one source into `stage`."""
    return [_materialize_bundle(b, stage) for b in _extract_source_bundles(source, repo)]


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


def _write_archive_readmes(stage: Path, results: list[dict]):
    summary = [
        '# 提示词与 Harness 结构索引',
        '',
        '各 Harness 按统一拆分组装规范存放（`assembly.md`、`system-prompts/`、`tools/`、`subagents/`、`mcp/`、`skills/`）。'
        '具体来源、提交 SHA 与文件哈希见 [INDEX.md](INDEX.md)。',
        '',
    ]
    priority = {'system-prompts': 0, 'tools': 1, 'subagents': 2, 'mcp': 3, 'skills': 4, 'other-prompts': 5}

    for result in results:
        source_dir = stage / result['vendor'] / result['id']
        origin_tag = f"（拆自 `{result['source_id']}`）" if result.get('source_id', result['id']) != result['id'] else ''
        extra_src_note = ''
        if result.get('extra_sources'):
            def _fmt_rev(c: str) -> str:
                return c if c.startswith('npm-') else c[:12]
            links = ', '.join(f"[{s['id']}]({s['repo']}) (`{_fmt_rev(s['commit'])}`)" for s in result['extra_sources'])
            extra_src_note = f'；补充合并来源：{links}'
        commit = str(result['commit'])
        if commit.startswith('npm-'):
            # npm sources are statically parsed by this project from official package artifacts.
            pkg = result.get('npm_package', '')
            version = commit.split('-')[1] if '-' in commit else commit.removeprefix('npm-')
            origin = (
                f'官方 npm 包 [`{pkg}@{version}`](https://www.npmjs.com/package/{quote(pkg, safe="/")}/v/{version})'
                f'（由本仓库 [claude_code_npm.py](../../../prompt_archive/claude_code_npm.py) 静态解析）'
            )
            origin_tag = ''
        else:
            origin = f'提交：`{commit}`'
        catalog = [
            f'# {result["vendor"]} / {result["id"]}',
            '',
            f'来源：[{result["repo"]}]({result["repo"]})，{origin}{origin_tag}{extra_src_note}。',
            '',
            f'类型：{result["kind"]}；许可声明：{result["license"]}',
            '',
            '- [组装顺序与加载协议（assembly.md）](assembly.md)',
            '',
        ]
        if result['unclassified_candidates']:
            catalog.extend([f"[待核对的候选来源（{len(result['unclassified_candidates'])}）](UNCLASSIFIED.md)", ''])
            pending = ['# 待核对的候选来源', '', '这些文件仅按路径启发式发现，尚未确认包含提示词。', '']
            for path in result['unclassified_candidates']:
                href = f"{result['repo'].removesuffix('.git')}/blob/{result['commit']}/{quote(path, safe='/')}"
                pending.append(f'- [{path}]({href})')
            (source_dir / 'UNCLASSIFIED.md').write_text('\n'.join(pending) + '\n', encoding='utf-8')

        categories = sorted(
            {e['category'] for e in result['files'] if e['category'] != 'root'},
            key=lambda name: (priority.get(name, 10), name),
        )
        counts_parts = []
        for category in categories:
            cat_entries = [item for item in result['files'] if item['category'] == category]
            counts_parts.append(f'{category}: {len(cat_entries)}')
            catalog.extend([f'## {category}', ''])
            for entry in cat_entries:
                rel = entry['rel_path']
                relative = quote(category + '/' + rel, safe='/')
                note = ' '.join(str(entry.get('description', '')).split())
                model = f" · 模型：`{entry['model']}`" if entry.get('model') else ''
                catalog.append(f'- [{rel}]({relative}){model} · [来源]({entry["source_url"]}) · {note}')
                entry_repo = entry.get('source_repo', result['repo'])
                entry_commit = entry.get('source_commit', result['commit'])
                for evidence in entry.get('evidence_paths', []):
                    if evidence == entry['source_path']:
                        continue
                    evidence_url = _source_file_url(entry_repo, entry_commit, evidence)
                    catalog.append(f'  - [调用链证据：{evidence}]({evidence_url})')
                for ex in entry.get('extra_source_links', []):
                    catalog.append(f'  - [补充来源 ({ex["source_id"]})：{ex["source_path"]}]({ex["source_url"]})')
            catalog.append('')

        (source_dir / 'README.md').write_text('\n'.join(catalog) + '\n', encoding='utf-8')
        link = quote(f'{result["vendor"]}/{result["id"]}/README.md', safe='/')
        stats = ' · '.join(counts_parts)
        summary.append(
            f'- [{result["vendor"]} / {result["id"]}]({link}) ({result["kind"]})：`{result["commit"][:12]}`；'
            f'{len(result["files"])} 个文件（{stats}），{len(result["unclassified_candidates"])} 个待检查候选。'
        )

    (stage / 'README.md').write_text('\n'.join(summary) + '\n', encoding='utf-8')


def _cmd_extract(args) -> int:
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
                load_manifest(markdown_index.read_text(encoding='utf-8'))
            else:
                previous = json.loads((target / 'index.json').read_text(encoding='utf-8'))
                if previous.get('format_version') not in (1, 2) or not isinstance(previous.get('sources'), list):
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
        raw_bundles: list[dict] = []
        npm_cache_root = os.environ.get('PROMPT_ARCHIVE_NPM_CACHE')
        for source in sources:
            transport = source.get('transport', 'git')
            if transport == 'npm':
                repo = (Path(npm_cache_root) / source['local']) if (args.clone and npm_cache_root) else (
                    (clones if args.clone else args.sources_dir) / source['local']
                )
                print(f'Extracting {source["id"]} (npm)...', flush=True)
                bundles = _extract_source_bundles(source, repo, fetch_remote=args.clone)
            else:
                repo = (clones if args.clone else args.sources_dir) / source['local']
                if args.clone:
                    print(f'Cloning {source["id"]}...', flush=True)
                    run('git', 'clone', '--quiet', '--depth', '1', '--no-tags', '--no-checkout', '--', source['repo'], str(repo))
                print(f'Extracting {source["id"]}...', flush=True)
                bundles = _extract_source_bundles(source, repo)
            raw_bundles.extend(bundles)
            total_files = sum(len(b['records']) for b in bundles)
            total_cands = sum(len(b['unclassified_candidates']) for b in bundles)
            print(f'  {len(bundles)} harness target(s), {total_files} record(s), {total_cands} unclassified candidates', flush=True)
        merged_bundles = _merge_harness_bundles(raw_bundles)
        results = [_materialize_bundle(b, stage) for b in merged_bundles]
        manifest = {'format_version': 2, 'sources': results}
        (stage / 'INDEX.md').write_text(dump_manifest(manifest), encoding='utf-8')
        _write_archive_readmes(stage, results)
        replace_tree(stage, target)
    print(f'Archive written to {target}')
    return 0


def _cmd_assemble(args) -> int:
    from .assembler import assemble_prompt, format_assembled_text

    split_csv = lambda s: [x.strip() for x in s.split(',') if x.strip()] if s else None
    result = assemble_prompt(
        args.archive,
        args.harness,
        model=args.model,
        tools=split_csv(args.tools),
        subagents=split_csv(args.subagents),
        skills=split_csv(args.skills),
        mcp=split_csv(args.mcp),
    )
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(format_assembled_text(result))
    return 0


def main(argv: list[str] | None = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    # Keep backwards compatibility when invoked directly with `--sources-dir` or `--clone` without subcommand.
    if raw_argv and raw_argv[0] in ('assemble', 'extract', 'drift', 'notify'):
        parser = argparse.ArgumentParser(description=__doc__)
        sub = parser.add_subparsers(dest='command', required=True)
        p_ext = sub.add_parser('extract', help='Extract prompt archive from upstream Git commits')
        mode = p_ext.add_mutually_exclusive_group(required=True)
        mode.add_argument('--sources-dir', type=Path, help='directory containing existing upstream clones')
        mode.add_argument('--clone', action='store_true', help='shallow-clone each configured default branch')
        p_ext.add_argument('--config-dir', type=Path, default=ROOT / 'config')
        p_ext.add_argument('--output', type=Path, default=ROOT / 'archive')

        p_asm = sub.add_parser('assemble', help='Assemble a prompt preview from extracted archive components')
        p_asm.add_argument('--archive', type=Path, default=ROOT / 'archive')
        p_asm.add_argument('--harness', required=True, help='Relative <Vendor>/<harness> path (e.g. Anthropic/claude-code)')
        p_asm.add_argument('--model', default=None, help='Model or mode slug inside system-prompts/')
        p_asm.add_argument('--tools', default=None, help='Comma-separated tool names to inject')
        p_asm.add_argument('--subagents', default=None, help='Comma-separated subagent names to inject')
        p_asm.add_argument('--skills', default=None, help='Comma-separated skill names to inject')
        p_asm.add_argument('--mcp', default=None, help='Comma-separated MCP server names to inject')
        p_asm.add_argument('--json', action='store_true', help='Emit structured JSON instead of Markdown preview')

        p_drift = sub.add_parser('drift', help='Compare upstream commits / manifests and render a drift report')
        p_drift.add_argument('--baseline', type=Path, default=None, help='previous archive INDEX.md')
        p_drift.add_argument('--current', type=Path, default=None, help='freshly extracted INDEX.md (enables offline diff)')
        p_drift.add_argument('--log', type=Path, default=None, help='extractor log to parse ERROR lines from')
        p_drift.add_argument('--config-dir', type=Path, default=ROOT / 'config')
        p_drift.add_argument('--json', type=Path, default=None, help='write the JSON report here')
        p_drift.add_argument('--markdown', type=Path, default=None, help='write the Markdown report here')

        p_not = sub.add_parser('notify', help='Deliver a drift report (step summary, GitHub issues, push)')
        p_not.add_argument('--report', type=Path, required=True, help='drift JSON report')
        p_not.add_argument('--markdown', type=Path, default=None, help='pre-rendered Markdown report (defaults to re-render)')
        p_not.add_argument('--repo', default=None, help='owner/name override for GitHub issue triage')
        p_not.add_argument('--run-url', default=None, help='workflow run URL to reference')
        args = parser.parse_args(raw_argv)
    else:
        parser = argparse.ArgumentParser(description=__doc__)
        mode = parser.add_mutually_exclusive_group(required=True)
        mode.add_argument('--sources-dir', type=Path, help='directory containing existing upstream clones')
        mode.add_argument('--clone', action='store_true', help='shallow-clone each configured default branch')
        parser.add_argument('--config-dir', type=Path, default=ROOT / 'config')
        parser.add_argument('--output', type=Path, default=ROOT / 'archive')
        args = parser.parse_args(raw_argv)
        args.command = 'extract'

    try:
        if args.command == 'assemble':
            return _cmd_assemble(args)
        if args.command == 'drift':
            from .drift import _cmd_drift
            return _cmd_drift(args)
        if args.command == 'notify':
            from .notify import _cmd_notify
            return _cmd_notify(args)
        return _cmd_extract(args)
    except (ArchiveError, FileNotFoundError, OSError, subprocess.CalledProcessError, UnicodeError, ValueError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print('ERROR: interrupted', file=sys.stderr)
        return 130


if __name__ == '__main__':
    sys.exit(main())
