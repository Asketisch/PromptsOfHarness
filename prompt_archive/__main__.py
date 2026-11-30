"""Archive tracked upstream prompt sources without executing upstream code."""
from __future__ import annotations

import argparse
from collections import defaultdict
import hashlib
import fnmatch
import json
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
        'claude-code-system-prompts': markdown_c,
    }
    if label not in adapters:
        raise ArchiveError('no Markdown extractor configured')

    records: list[dict] = []
    if label in ('system-prompts-leaks', 'claude-code-system-prompts'):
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

    # Specialized extractors across all harnesses (skills+scripts, subagents, PiebaldAI tools, MCP protocols)
    records.extend(skills.extract_skills(label, read_source, sorted_files, allow_empty_paths=allow_empty))
    records.extend(subagents.extract_subagents(label, read_source, sorted_files))
    if label == 'claude-code-system-prompts':
        records.extend(tool_schema.extract_tools(label, read_source, sorted_files))
    records.extend(assembly.extract_mcp_protocols(label, read_source, sorted_files))
    return records


def collect(source: dict, repo: Path, stage: Path) -> list[dict]:
    """Extract structured prompt/tool/subagent/skill/MCP artifacts into staged harness directories."""
    from . import assembly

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

        # Group records by target `(vendor, harness)` directory
        grouped_records: dict[tuple[str, str], list[dict]] = defaultdict(list)
        for rec in records:
            tv = rec.get('target_vendor', source['vendor'])
            th = rec.get('target_harness', label)
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9 ._-]*', tv) or tv in ('.', '..'):
                raise ArchiveError(f'invalid target vendor: {tv}')
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', th) or th in ('.', '..'):
                raise ArchiveError(f'invalid target harness: {th}')
            grouped_records[(tv, th)].append(rec)

        # Ensure primary harness directory is present for unclassified candidates tracking
        primary_key = (source['vendor'], label)
        used_sources: set[str] = set()
        used_paths: set[Path] = set()
        results: list[dict] = []

        for (tv, th), h_records in sorted(grouped_records.items()):
            asm_doc = assembly.render_assembly_doc(th, tv, source['kind'], source['repo'], commit, set(files), h_records)
            h_all = [*h_records, asm_doc]
            entries: list[dict] = []
            for record in h_all:
                category = record.get('category', '')
                name = record.get('name', '')
                rel_path = record.get('rel_path') or f'{name}.md'
                path = record.get('source_path', '')
                raw_bytes = record.get('content')
                text = record.get('text')
                allow_empty_rec = bool(record.get('allow_empty'))

                if category != 'root' and not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', category):
                    raise ArchiveError(f'invalid extracted prompt category: {category}')
                _validate_rel_parts(rel_path)
                if path not in files:
                    raise ArchiveError(f'missing source path for {category}/{rel_path}: {path}')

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
                used_sources.add(path)
                used_sources.update(item for item in record.get('evidence_paths', []) if item in files)

                output = stage / output_path
                output.parent.mkdir(parents=True, exist_ok=True)
                output.write_bytes(content)

                url = f"{source['repo'].removesuffix('.git')}/blob/{commit}/{quote(path, safe='/')}"
                meta_extra = {
                    k: v for k, v in record.items()
                    if k not in ('text', 'content', 'name', 'category', 'source_path', 'rel_path',
                                 'target_vendor', 'target_harness', 'allow_empty')
                }
                entries.append({
                    'path': output_path.as_posix(),
                    'category': category,
                    'rel_path': rel_path,
                    'source_path': path,
                    'source_url': url,
                    'sha256': hashlib.sha256(content).hexdigest(),
                    'bytes': len(content),
                    **meta_extra,
                })

            is_primary = (tv, th) == primary_key
            results.append({
                'id': th,
                'source_id': label,
                'vendor': tv,
                'repo': source['repo'],
                'kind': source['kind'],
                'license': source['license'],
                'commit': commit,
                'default_branch': branch,
                'checked_out_branch': checked_out_branch,
                'method': 'static extraction from tracked Git commit into structured Markdown and scoped skill scripts',
                'notes': source.get('notes', []),
                'rules': rule_counts if is_primary else [],
                'unclassified_candidates': [],
                'files': entries,
            })

        roots = source.get('candidate_roots', [])
        candidates = sorted(
            p for p in files if p not in used_sources
            and any(p == root.rstrip('/') or p.startswith(root.rstrip('/') + '/') for root in roots)
            and Path(p).suffix.lower() in TEXT_SUFFIXES and CANDIDATE.search(p)
        )
        # Attach unclassified candidates to primary result (or first result if primary was fully split).
        attached = next((r for r in results if (r['vendor'], r['id']) == primary_key), results[0])
        attached['unclassified_candidates'] = candidates
        return results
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
        catalog = [
            f'# {result["vendor"]} / {result["id"]}',
            '',
            f'来源：[{result["repo"]}]({result["repo"]})，提交：`{result["commit"]}`{origin_tag}。',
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
                for evidence in entry.get('evidence_paths', []):
                    if evidence == entry['source_path']:
                        continue
                    evidence_url = f"{result['repo'].removesuffix('.git')}/blob/{result['commit']}/{quote(evidence, safe='/')}"
                    catalog.append(f'  - [调用链证据：{evidence}]({evidence_url})')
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
        results: list[dict] = []
        for source in sources:
            repo = (clones if args.clone else args.sources_dir) / source['local']
            if args.clone:
                print(f'Cloning {source["id"]}...', flush=True)
                run('git', 'clone', '--quiet', '--depth', '1', '--no-tags', '--no-checkout', '--', source['repo'], str(repo))
            print(f'Extracting {source["id"]}...', flush=True)
            harnesses = collect(source, repo, stage)
            results.extend(harnesses)
            total_files = sum(len(h['files']) for h in harnesses)
            total_cands = sum(len(h['unclassified_candidates']) for h in harnesses)
            print(f'  {len(harnesses)} harness(es), {total_files} files, {total_cands} unclassified candidates', flush=True)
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
    if raw_argv and raw_argv[0] in ('assemble', 'extract'):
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
        return _cmd_extract(args)
    except (ArchiveError, FileNotFoundError, OSError, subprocess.CalledProcessError, UnicodeError, ValueError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
