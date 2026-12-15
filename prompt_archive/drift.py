"""Detect upstream drift for the prompt archive and render a triage report.

Two modes:
- Offline (`--current`): diff the freshly extracted manifest against the
  baseline manifest to catch silent extraction losses (missing files, dropped
  rule matches, large per-file byte shrinkage).
- Online (no `--current`): probe each configured source's remote state (git
  `ls-remote` HEAD, or the npm registry `latest` dist-tag) and compare it with
  the baseline manifest commits, without extracting any content.

Extractor failures parsed from the log always dominate the per-source status,
so a run that aborts mid-extraction still reports which upstream sources
moved. All network access is read-only; upstream code is never executed.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from .manifest import load_manifest


STATUS_ORDER = ('failed', 'shrunk', 'updated', 'unchanged', 'unknown')
STATUS_ICONS = {'failed': '🔴', 'shrunk': '🟡', 'updated': '🟢', 'unchanged': '⚪', 'unknown': '❓'}
SEVERITY = {status: rank for rank, status in enumerate(STATUS_ORDER)}
BYTE_DROP_RATIO = 0.7  # a file keeping <70% of its bytes counts as shrinkage
BYTE_DROP_MIN = 200  # ignore noise on tiny files
DEFAULT_NPM_PKG = '@anthropic-ai/claude-code'

ERROR_RE = re.compile(
    r'^ERROR:\s*(?P<label>.+?) \((?P<repo>https://[^(),]+), commit (?P<commit>[^(),]+)\): (?P<msg>.+)$')
EXTRACTING_RE = re.compile(r'^Extracting (\S+?)(?: \([^)]*\))?\.{3}(?:\s|$)')
NEEDS_REVIEW_RE = re.compile(r'needs review:\s*(?P<path>\S+)\s*$')

# Where each hash-pinned upstream file is maintained in this repo, so the
# report can point directly at the table that needs a new sha256.
PIN_LOCATIONS = (
    ('apps/zcode-cli/', 'prompt_archive/assembled_a.py (ZCODE_EVIDENCE)'),
    ('packages/agent-core-v2/', 'prompt_archive/assembled_a.py (KIMI_EVIDENCE)'),
    ('packages/core/src/core/prompts.test.ts', 'prompt_archive/scenarios_gemini.py (TEST_EVIDENCE)'),
    ('packages/core/src/config/models.ts', 'prompt_archive/scenarios_gemini.py (TEST_EVIDENCE)'),
    ('packages/core/', 'prompt_archive/scenarios_gemini.py (TEST_EVIDENCE)'),
    ('codex-rs/', 'prompt_archive/scenarios_a.py (RENDERER_EVIDENCE)'),
)


def default_fetch_bytes(url: str) -> bytes:
    """Reuse the archiver's fetcher, falling back to `curl` when Python's TLS
    trust store is unavailable (e.g. macOS python.org builds without Certifi)."""
    from .claude_code_npm import _download_bytes
    try:
        return _download_bytes(url)
    except (OSError, ValueError) as exc:
        if 'CERTIFICATE_VERIFY_FAILED' not in str(exc):
            raise
        import subprocess
        result = subprocess.run(['curl', '-fsSL', '--max-time', '120', '--', url],
                                check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.stdout


def default_run_git(*args: str) -> str:
    from .__main__ import run
    return run(*args)


def default_load_sources(config_dir: Path) -> list[dict]:
    from .__main__ import load_sources
    return load_sources(config_dir)


def github_slug(repo: str) -> str:
    return repo.removeprefix('https://github.com/').removesuffix('.git').strip('/')


def short_commit(commit: str | None) -> str:
    text = str(commit or '?')
    if text == '?':
        return '?'
    return text if text.startswith('npm-') else text[:12]


def compare_url(repo: str, old: str | None, new: str | None, npm_pkg: str = DEFAULT_NPM_PKG) -> str | None:
    if not repo.startswith('https://github.com/'):
        return None
    if new and str(new).startswith('npm-'):
        version = str(new).split('-', 2)[1] if '-' in str(new) else str(new)
        return f'https://www.npmjs.com/package/{npm_pkg}/v/{version}'
    if old and new and old != new and not str(old).startswith('npm-'):
        return f'https://github.com/{github_slug(repo)}/compare/{old[:12]}...{new[:12]}'
    return None


def parse_error_log(text: str | None) -> list[dict]:
    """Parse `ERROR: <label> (<repo>, commit <sha>): <message>` lines (last wins).

    When the wrapper pattern does not match (e.g. config-level failures), the
    failing source is inferred from the most recent `Extracting <id>...` line.
    """
    errors = []
    extracting = None
    for line in (text or '').splitlines():
        match = EXTRACTING_RE.match(line)
        if match:
            extracting = match.group(1)
            continue
        if not line.startswith('ERROR:'):
            continue
        match = ERROR_RE.match(line)
        if match:
            errors.append({
                'label': match['label'].strip(),
                'repo': match['repo'].strip(),
                'commit': match['commit'].strip(),
                'message': match['msg'].strip(),
                'raw': line,
            })
        else:
            errors.append({'label': extracting, 'repo': None, 'commit': None,
                           'message': line[len('ERROR:'):].strip(), 'raw': line})
    return errors


def pin_location(path: str) -> str | None:
    for prefix, location in PIN_LOCATIONS:
        if path.startswith(prefix):
            return location
    return None


def new_hash_hint(message: str, commit: str | None, repo: str | None, fetch_bytes) -> dict | None:
    """Fetch the pinned upstream file at the failing commit and compute its new sha256."""
    match = NEEDS_REVIEW_RE.search(message or '')
    if not match:
        return None
    path = match['path']
    hint = {'path': path, 'pin_location': pin_location(path), 'url': None, 'sha256': None, 'error': None}
    if not commit or commit == 'unresolved' or not repo or not repo.startswith('https://github.com/'):
        hint['error'] = '无法解析失败提交；请手动探测上游文件哈希'
        return hint
    url = f'https://raw.githubusercontent.com/{github_slug(repo)}/{commit}/{path.lstrip("/")}'
    hint['url'] = url
    try:
        data = fetch_bytes(url)
        hint['sha256'] = hashlib.sha256(data).hexdigest()
    except Exception as exc:  # noqa: BLE001 - report the fetch failure, keep triaging
        hint['error'] = f'抓取失败：{exc}'
    return hint


def index_manifest(manifest: dict | None) -> dict:
    """Map upstream source_id -> {vendor, repo, kind, npm_package, commits, harnesses}."""
    result: dict[str, dict] = {}
    for entry in (manifest or {}).get('sources', []):
        sid = str(entry.get('source_id', entry.get('id', '')))
        record = result.setdefault(sid, {
            'vendor': entry.get('vendor', ''),
            'repo': entry.get('repo', ''),
            'kind': entry.get('kind', ''),
            'npm_package': entry.get('npm_package', ''),
            'commits': set(),
            'harnesses': {},
        })
        if entry.get('commit'):
            record['commits'].add(str(entry['commit']))
        record['harnesses'][str(entry.get('id', ''))] = entry
        for extra in entry.get('extra_sources', []) or []:
            extra_id = str(extra.get('id', ''))
            if not extra_id:
                continue
            extra_record = result.setdefault(extra_id, {
                'vendor': record['vendor'], 'repo': str(extra.get('repo', '')), 'kind': '',
                'npm_package': '', 'commits': set(), 'harnesses': {},
            })
            if extra.get('commit'):
                extra_record['commits'].add(str(extra['commit']))
    return result


def diff_harness(old: dict, new: dict) -> dict:
    """Diff one harness manifest entry: files, rule match counts, candidates."""
    old_files = {f.get('path', ''): f for f in old.get('files', [])}
    new_files = {f.get('path', ''): f for f in new.get('files', [])}
    added = sorted(set(new_files) - set(old_files))
    removed = sorted(set(old_files) - set(new_files))
    changed = []
    byte_drops = []
    for path in sorted(set(old_files) & set(new_files)):
        if old_files[path].get('sha256') != new_files[path].get('sha256'):
            changed.append(path)
        before = int(old_files[path].get('bytes', 0) or 0)
        after = int(new_files[path].get('bytes', 0) or 0)
        if before >= BYTE_DROP_MIN and after < before * BYTE_DROP_RATIO:
            byte_drops.append({'path': path, 'before': before, 'after': after})
    old_rules = {r.get('category', ''): int(r.get('count', 0) or 0) for r in old.get('rules', [])}
    new_rules = {r.get('category', ''): int(r.get('count', 0) or 0) for r in new.get('rules', [])}
    rule_drops = [{'category': cat, 'before': old_rules[cat], 'after': new_rules.get(cat, 0)}
                  for cat in sorted(old_rules) if new_rules.get(cat, 0) < old_rules[cat]]
    old_cands = old.get('unclassified_candidates', []) or []
    new_cands = new.get('unclassified_candidates', []) or []
    status = 'unchanged'
    if rule_drops or byte_drops or len(removed) > len(added):
        status = 'shrunk'
    elif added or changed:
        status = 'updated'
    return {
        'id': str(new.get('id', old.get('id', ''))),
        'status': status,
        'files_before': len(old_files),
        'files_after': len(new_files),
        'added': added,
        'removed': removed,
        'changed': changed,
        'rule_drops': rule_drops,
        'byte_drops': byte_drops,
        'candidates_before': len(old_cands),
        'candidates_after': len(new_cands),
    }


def probe_upstream(sources: list[dict], *, run_git, fetch_bytes) -> dict[str, dict]:
    """Resolve each configured source's current remote commit (read-only)."""
    probes: dict[str, dict] = {}
    for source in sources:
        sid = str(source['id'])
        transport = source.get('transport', 'git')
        npm_package = ''
        try:
            if transport == 'npm':
                npm_package = source.get('npm_package', DEFAULT_NPM_PKG)
                meta = json.loads(fetch_bytes(f'https://registry.npmjs.org/{npm_package}/latest').decode('utf-8'))
                version = str(meta.get('version', ''))
                shasum = str((meta.get('dist') or {}).get('shasum', ''))
                commit = f'npm-{version}-{shasum[:12]}' if shasum else f'npm-{version}'
            else:
                out = run_git('git', 'ls-remote', source['repo'], 'HEAD')
                line = out.splitlines()[0] if out.splitlines() else ''
                commit = line.split('\t', 1)[0].strip()
            probes[sid] = {'commit': commit or None, 'error': None, 'npm_package': npm_package}
        except Exception as exc:  # noqa: BLE001 - a single remote failing must not abort the probe
            probes[sid] = {'commit': None, 'error': str(exc), 'npm_package': npm_package}
    return probes


def _pick_commit(commits: set[str]) -> str | None:
    return sorted(commits)[0] if commits else None


def _worst(statuses: list[str]) -> str:
    return min(statuses, key=lambda status: SEVERITY.get(status, len(SEVERITY)))


def _fallback_source(sid: str, base_rec: dict | None) -> dict:
    if base_rec and base_rec.get('npm_package'):
        return {'id': sid, 'repo': base_rec.get('repo', ''), 'transport': 'npm',
                'npm_package': base_rec['npm_package']}
    return {'id': sid, 'repo': (base_rec or {}).get('repo', '')}


def build_report(baseline_manifest: dict | None, current_manifest: dict | None, sources: list[dict] | None,
                 log_text: str | None, *, fetch_bytes=None, run_git=None, notes: list[str] | None = None) -> dict:
    fetch_bytes = fetch_bytes or default_fetch_bytes
    run_git = run_git or default_run_git
    notes = list(notes or [])
    baseline = index_manifest(baseline_manifest)
    current = index_manifest(current_manifest) if current_manifest is not None else None
    mode = 'offline' if current is not None else 'online'
    if baseline_manifest is None:
        notes.append('baseline 清单缺失或无效；无法计算提交对比')

    errors = parse_error_log(log_text)
    last_error = errors[-1] if errors else None
    if last_error and not last_error.get('label'):
        notes.append('无法从日志定位失败来源：' + last_error['message'][:120])

    if current is not None:
        ids = sorted(set(baseline) | set(current))
    else:
        configured = sources
        if configured is None:
            notes.append('未提供来源配置；仅基于 baseline 清单探测')
            configured = []
        ids = sorted(set(baseline) | {str(s['id']) for s in configured})
    config_by_id = {str(s['id']): s for s in (sources or [])}

    probes = {}
    if mode == 'online':
        probe_targets = [config_by_id.get(sid) or _fallback_source(sid, baseline.get(sid)) for sid in ids]
        probes = probe_upstream(probe_targets, run_git=run_git, fetch_bytes=fetch_bytes)

    report_sources = []
    for sid in ids:
        base_rec = baseline.get(sid)
        cur_rec = current.get(sid) if current else None
        repo = (cur_rec or base_rec or {}).get('repo') or config_by_id.get(sid, {}).get('repo', '')
        vendor = (cur_rec or base_rec or {}).get('vendor') or config_by_id.get(sid, {}).get('vendor', '')
        kind = (cur_rec or base_rec or {}).get('kind') or config_by_id.get(sid, {}).get('kind', '')
        npm_pkg = (base_rec or {}).get('npm_package') or config_by_id.get(sid, {}).get('npm_package', '') or DEFAULT_NPM_PKG

        old_commit = _pick_commit(base_rec['commits']) if base_rec else None
        new_commit = _pick_commit(cur_rec['commits']) if cur_rec else None
        harness_diffs = []
        if current is not None:
            harness_ids = sorted(set((base_rec or {}).get('harnesses', {})) | set((cur_rec or {}).get('harnesses', {})))
            for hid in harness_ids:
                old_entry = (base_rec or {}).get('harnesses', {}).get(hid)
                new_entry = (cur_rec or {}).get('harnesses', {}).get(hid)
                if new_entry is None:
                    harness_diffs.append({
                        'id': hid, 'status': 'shrunk',
                        'files_before': len((old_entry or {}).get('files', [])), 'files_after': 0,
                        'added': [], 'removed': ['<harness disappeared>'], 'changed': [],
                        'rule_drops': [], 'byte_drops': [],
                        'candidates_before': len((old_entry or {}).get('unclassified_candidates', []) or []),
                        'candidates_after': 0,
                    })
                elif old_entry is None:
                    harness_diffs.append({
                        'id': hid, 'status': 'updated', 'files_before': 0,
                        'files_after': len(new_entry.get('files', [])),
                        'added': ['<new harness>'], 'removed': [], 'changed': [],
                        'rule_drops': [], 'byte_drops': [],
                        'candidates_before': 0,
                        'candidates_after': len(new_entry.get('unclassified_candidates', []) or []),
                    })
                else:
                    harness_diffs.append(diff_harness(old_entry, new_entry))

        if mode == 'offline':
            statuses = [h['status'] for h in harness_diffs] or ['unchanged' if base_rec else 'unknown']
            status = _worst(statuses)
            if not base_rec:
                notes.append(f'来源 {sid} 不在 baseline 清单中')
        else:
            probe = probes.get(sid) or {'commit': None, 'error': 'source not probed'}
            new_commit = probe.get('commit')
            if probe.get('error'):
                status = 'unknown'
            elif new_commit and (not base_rec or new_commit != old_commit):
                status = 'updated'
                if not base_rec:
                    notes.append(f'来源 {sid} 首次纳入探测')
            elif new_commit:
                status = 'unchanged'
            else:
                status = 'unknown'

        error_entry = None
        if last_error and last_error.get('label') == sid:
            status = 'failed'
            error_entry = {
                'message': last_error['message'],
                'commit': last_error['commit'],
                'needs_review': new_hash_hint(last_error['message'], last_error['commit'], last_error['repo'], fetch_bytes),
            }
        elif status == 'unknown' and (probe_error := (probes.get(sid) or {}).get('error')):
            error_entry = {'message': f'远端探测失败：{probe_error}', 'commit': None, 'needs_review': None}

        report_sources.append({
            'source_id': sid,
            'vendor': vendor,
            'repo': repo,
            'kind': kind,
            'status': status,
            'old_commit': old_commit,
            'new_commit': new_commit,
            'compare_url': compare_url(repo, old_commit, new_commit, npm_pkg),
            'error': error_entry,
            'harnesses': harness_diffs,
        })

    summary = {status: 0 for status in STATUS_ORDER}
    for entry in report_sources:
        summary[entry['status']] += 1
    report_sources.sort(key=lambda e: (SEVERITY[e['status']], e['source_id']))
    return {
        'generated_at': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'mode': mode,
        'run_url': None,
        'summary': summary,
        'notes': notes,
        'sources': report_sources,
    }


def _rev_display(entry: dict) -> str:
    old, new = short_commit(entry.get('old_commit')), short_commit(entry.get('new_commit'))
    if old == new or new == '?':
        return old
    return f'{old} → {new}'


def _harness_detail_lines(entry: dict, limit: int = 6) -> list[str]:
    lines = []
    for harness in entry.get('harnesses', []):
        facts = []
        if harness['rule_drops']:
            facts.append('规则命中下降：' + '、'.join(
                f"{d['category']} {d['before']}→{d['after']}" for d in harness['rule_drops']))
        if harness['removed']:
            shown = ', '.join(harness['removed'][:limit])
            suffix = ' 等' if len(harness['removed']) > limit else ''
            facts.append(f"移除 {len(harness['removed'])} 个文件：{shown}{suffix}")
        if harness['byte_drops']:
            facts.append('字节骤降：' + '、'.join(
                f"{d['path']} {d['before']}→{d['after']}" for d in harness['byte_drops'][:limit]))
        if harness['added'] or harness['changed']:
            facts.append(f"新增 {len(harness['added'])} 个、更新 {len(harness['changed'])} 个文件")
        if facts:
            lines.append(f"- `{harness['id']}`（{harness['files_before']}→{harness['files_after']} 文件）："
                         + '；'.join(facts))
    return lines


def render_markdown(report: dict) -> str:
    summary = report['summary']
    lines = [f"# 上游变更报告（{report['mode']}）", '']
    lines.append('统计：' + ' · '.join(
        f"{STATUS_ICONS[status]} {status} {summary[status]}" for status in STATUS_ORDER))
    lines += ['', '| 状态 | 来源 | 提交 | 说明 |', '| --- | --- | --- | --- |']
    for entry in report['sources']:
        if entry.get('error'):
            reason = entry['error']['message'].splitlines()[0][:120]
        elif entry['status'] == 'updated' and entry['harnesses']:
            reason = f"{sum(len(h['added']) + len(h['changed']) for h in entry['harnesses'])} 个文件变化"
        elif entry['status'] == 'updated' and not entry['harnesses']:
            reason = '上游提交已前进（内容影响未知，需抽取确认）'
        else:
            reason = ''
        lines.append(f"| {STATUS_ICONS[entry['status']]} `{entry['status']}` | {entry['vendor']} / `{entry['source_id']}` "
                     f"| {_rev_display(entry)} | {reason} |")
    detail_blocks = []
    for entry in report['sources']:
        details = []
        if entry.get('error'):
            details.append(f"错误：`{entry['error']['message']}`")
            hint = entry['error'].get('needs_review')
            if hint:
                sha = f"`{hint['sha256']}`" if hint.get('sha256') else '（抓取失败，请手动计算）'
                where = f"，更新位置 {hint['pin_location']}" if hint.get('pin_location') else ''
                details.append(f"重钉提示：`{hint['path']}` 在失败提交下的新 sha256 为 {sha}{where}")
        if entry.get('compare_url'):
            details.append(f"对比：{entry['compare_url']}")
        details.extend(_harness_detail_lines(entry))
        if entry['status'] == 'updated' and not entry['harnesses'] and report['mode'] == 'online':
            details.append('上游提交已前进；本次未抽取内容，影响未知。')
        if details:
            detail_blocks.append((entry, details))
    if detail_blocks:
        lines += ['', '## 需要关注的来源']
        for entry, details in detail_blocks:
            lines += ['', f"### {STATUS_ICONS[entry['status']]} {entry['vendor']} / `{entry['source_id']}` "
                         f"（{_rev_display(entry)}）"]
            lines.extend(f'- {item}' for item in details)
    if report.get('notes'):
        lines += ['', '## 备注', *[f'- {note}' for note in report['notes']]]
    lines.append('')
    return '\n'.join(lines)


def _cmd_drift(args, *, fetch_bytes=None, run_git=None, load_sources=None) -> int:
    fetch_bytes = fetch_bytes or default_fetch_bytes
    run_git = run_git or default_run_git
    load_sources = load_sources or default_load_sources
    notes: list[str] = []
    baseline_manifest = None
    if args.baseline and Path(args.baseline).is_file():
        try:
            baseline_manifest = load_manifest(Path(args.baseline).read_text(encoding='utf-8'))
        except ValueError as exc:
            notes.append(f'baseline 清单解析失败：{exc}')
    current_manifest = None
    if args.current:
        try:
            current_manifest = load_manifest(Path(args.current).read_text(encoding='utf-8'))
        except (ValueError, OSError) as exc:
            # A missing/invalid current manifest (e.g. first run, aborted extraction
            # with no archive yet) degrades to online probing instead of failing.
            notes.append(f'current 清单不可用，退化为联网探测：{exc}')
    log_text = None
    if args.log:
        log_path = Path(args.log)
        if log_path.is_file():
            log_text = log_path.read_text(encoding='utf-8', errors='replace')
        else:
            notes.append(f'抽取日志不存在：{args.log}')
    sources = None
    if not args.current:
        try:
            sources = load_sources(args.config_dir)
        except Exception as exc:  # noqa: BLE001 - report-only tool must stay usable without config
            notes.append(f'来源配置加载失败：{exc}')
    report = build_report(baseline_manifest, current_manifest, sources, log_text,
                          fetch_bytes=fetch_bytes, run_git=run_git, notes=notes)
    markdown = render_markdown(report)
    if args.json:
        Path(args.json).write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if args.markdown:
        Path(args.markdown).write_text(markdown, encoding='utf-8')
    if not args.json and not args.markdown:
        print(markdown, end='')
    return 0
