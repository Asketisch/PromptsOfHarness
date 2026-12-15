"""Deliver a drift report: GitHub step summary, triage issues, chat/mobile push.

Consumes the JSON report produced by `prompt_archive drift`. Every channel is
optional and fails soft: a broken webhook or API error is reported to stderr
but never turns a healthy archive update red.

- Full markdown report -> `$GITHUB_STEP_SUMMARY` (when running in Actions).
- 🔴 failures   -> `[drift] <source>: <reason>` issue (deduplicated by title,
  re-opened as a comment on the existing issue). Closed automatically by the
  next successful extraction run.
- 🟡 shrinkage  -> `[suspect] <source>: <reason>` issue (never auto-closed).
- Chat/mobile   -> pluggable adapter selected by `DRIFT_NOTIFY_KIND`
  (feishu / wecom / telegram / bark) posting to `DRIFT_WEBHOOK_URL`.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

from .drift import STATUS_ICONS, STATUS_ORDER, render_markdown


LABEL = 'upstream-drift'
LABEL_COLOR = 'd93f0b'
DRIFT_PREFIX = '[drift] '
SUSPECT_PREFIX = '[suspect] '
PUSH_TEXT_LIMIT = 1800
USER_AGENT = 'Prompts-Art-Notifier/1.0'


class NotifyError(Exception):
    pass


class GitHub:
    """Minimal GitHub REST client for issue triage (urlopen is injectable)."""

    def __init__(self, token: str, repo: str, urlopen=None):
        self.token = token
        self.base = f'https://api.github.com/repos/{repo}'
        self.urlopen = urlopen or urllib.request.urlopen

    def request(self, method: str, path: str, payload: dict | None = None):
        url = path if path.startswith('http') else f'{self.base}/{path.lstrip("/")}'
        body = json.dumps(payload).encode('utf-8') if payload is not None else None
        req = urllib.request.Request(url, data=body, method=method, headers={
            'Authorization': f'Bearer {self.token}',
            'Accept': 'application/vnd.github+json',
            'Content-Type': 'application/json',
            'User-Agent': USER_AGENT,
        })
        try:
            with self.urlopen(req, timeout=30) as resp:
                data = resp.read()
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode('utf-8', 'replace')[:200] if hasattr(exc, 'read') else ''
            raise NotifyError(f'GitHub API {method} {path}: HTTP {exc.code}: {detail}') from exc
        except (OSError, ValueError) as exc:
            raise NotifyError(f'GitHub API {method} {path}: {exc}') from exc
        return json.loads(data) if data else None

    def ensure_label(self) -> None:
        try:
            self.request('GET', f'labels/{LABEL}')
            return
        except NotifyError:
            pass
        try:
            self.request('POST', 'labels', {
                'name': LABEL, 'color': LABEL_COLOR,
                'description': 'Upstream prompt source drift triage',
            })
        except NotifyError as exc:
            print(f'notify: could not ensure label {LABEL}: {exc}', file=sys.stderr)

    def open_issues(self) -> list[dict]:
        issues = []
        page = 1
        while page <= 3:  # 300 open triage issues is far beyond realistic
            data = self.request('GET', f'issues?state=open&labels={LABEL}&per_page=100&page={page}')
            items = data if isinstance(data, list) else []
            issues.extend(item for item in items if 'pull_request' not in item)
            if len(items) < 100:
                break
            page += 1
        return issues


def short_reason(entry: dict) -> str:
    if entry.get('error'):
        return entry['error']['message'].splitlines()[0][:80] or '解析失败'
    parts = []
    for harness in entry.get('harnesses', []):
        if harness.get('status') != 'shrunk':
            continue
        for drop in harness.get('rule_drops', [])[:2]:
            parts.append(f"{harness['id']} {drop['category']} {drop['before']}→{drop['after']}")
        if harness.get('removed'):
            parts.append(f"{harness['id']} 移除 {len(harness['removed'])} 个文件")
        for drop in harness.get('byte_drops', [])[:1]:
            parts.append(f"{harness['id']} {drop['path']} {drop['before']}→{drop['after']} 字节")
    return '；'.join(parts)[:100] or '归档缩水'


def issue_body(entry: dict, run_url: str | None) -> str:
    lines = [f"上游仓库：{entry.get('repo') or '(未知)'}",
             f"提交：`{entry.get('old_commit') or '?'} → {entry.get('new_commit') or '?'}`"]
    if entry.get('compare_url'):
        lines.append(f"对比：{entry['compare_url']}")
    if entry.get('error'):
        lines.append(f"错误：`{entry['error']['message']}`")
        hint = entry['error'].get('needs_review')
        if hint:
            sha = f"`{hint['sha256']}`" if hint.get('sha256') else '（抓取失败，请手动计算）'
            where = f"，更新位置 {hint['pin_location']}" if hint.get('pin_location') else ''
            lines.append(f"重钉提示：`{hint['path']}` 在失败提交下的新 sha256 为 {sha}{where}")
    from .drift import _harness_detail_lines
    lines.extend(_harness_detail_lines(entry))
    if run_url:
        lines.append(f"运行：{run_url}")
    lines.append('_由 Prompts-Art drift notifier 自动创建_')
    return '\n'.join(lines)


def sync_issues(gh: GitHub, report: dict, run_url: str | None) -> dict:
    """Create/comment `[drift]`/`[suspect]` issues; close `[drift]` after a healthy extraction."""
    results = {'created': [], 'commented': [], 'closed': []}
    gh.ensure_label()
    open_issues = gh.open_issues()
    by_title = {issue.get('title', ''): issue for issue in open_issues}

    for entry in report['sources']:
        if entry['status'] not in ('failed', 'shrunk'):
            continue
        prefix = DRIFT_PREFIX if entry['status'] == 'failed' else SUSPECT_PREFIX
        title = f"{prefix}{entry['source_id']}: {short_reason(entry)}"
        body = issue_body(entry, run_url)
        existing = by_title.get(title)
        if existing:
            gh.request('POST', f"issues/{existing['number']}/comments", {'body': body})
            results['commented'].append(title)
        else:
            created = gh.request('POST', 'issues', {'title': title, 'body': body, 'labels': [LABEL]})
            results['created'].append(f"{title} -> #{created.get('number', '?')}")
            by_title[title] = created

    healthy_run = report.get('mode') == 'offline' and not any(
        entry['status'] == 'failed' for entry in report['sources'])
    if healthy_run:
        for issue in open_issues:
            title = issue.get('title', '')
            if not title.startswith(DRIFT_PREFIX):
                continue  # [suspect] issues are never auto-closed
            sid = title[len(DRIFT_PREFIX):].split(':', 1)[0].strip()
            still_failing = any(entry['source_id'] == sid and entry['status'] == 'failed'
                                for entry in report['sources'])
            if still_failing:
                continue
            gh.request('POST', f"issues/{issue['number']}/comments",
                       {'body': f'上游恢复：抽取成功，归档已更新。运行：{run_url or "(本地运行)"}'})
            gh.request('PATCH', f"issues/{issue['number']}", {'state': 'closed'})
            results['closed'].append(title)
    return results


def _feishu_payload(text: str) -> dict:
    return {'msg_type': 'text', 'content': {'text': text}}


def _wecom_payload(text: str) -> dict:
    return {'msgtype': 'text', 'text': {'content': text}}


def _telegram_payload(text: str, chat_id: str) -> dict:
    if not chat_id:
        raise NotifyError('telegram 需要 DRIFT_CHAT_ID')
    return {'chat_id': chat_id, 'text': text}


def _bark_payload(text: str) -> dict:
    return {'title': 'Prompts-Art 上游变更', 'body': text, 'group': 'Prompts-Art'}


_ADAPTERS = {
    'feishu': lambda text, chat_id: _feishu_payload(text),
    'wecom': lambda text, chat_id: _wecom_payload(text),
    'telegram': _telegram_payload,
    'bark': lambda text, chat_id: _bark_payload(text),
}


def send(kind: str, url: str, text: str, chat_id: str = '', urlopen=None) -> None:
    adapter = _ADAPTERS.get(kind.strip().lower())
    if adapter is None:
        raise NotifyError(f'未知推送类型 {kind}（支持：{", ".join(sorted(_ADAPTERS))}）')
    payload = adapter(text, chat_id)
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                                 method='POST', headers={'Content-Type': 'application/json',
                                                         'User-Agent': USER_AGENT})
    try:
        with (urlopen or urllib.request.urlopen)(req, timeout=30) as resp:
            resp.read()
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode('utf-8', 'replace')[:200] if hasattr(exc, 'read') else ''
        raise NotifyError(f'推送失败（{kind}）：HTTP {exc.code}: {detail}') from exc
    except (OSError, ValueError) as exc:
        raise NotifyError(f'推送失败（{kind}）：{exc}') from exc


def render_push_text(report: dict, limit: int = PUSH_TEXT_LIMIT) -> str:
    summary = report['summary']
    lines = ['Prompts-Art 上游变更报告', '统计：' + ' · '.join(
        f"{STATUS_ICONS[status]}{summary[status]}" for status in STATUS_ORDER)]
    for entry in report['sources']:
        if entry['status'] == 'unchanged':
            continue
        reason = short_reason(entry) if entry['status'] in ('failed', 'shrunk') else ''
        if entry['status'] == 'updated':
            if entry['harnesses']:
                reason = f"{sum(len(h['added']) + len(h['changed']) for h in entry['harnesses'])} 个文件变化"
            else:
                reason = '上游提交已前进'
        rev = f"{entry.get('old_commit') or '?'} → {entry.get('new_commit') or '?'}"
        lines.append(f"{STATUS_ICONS[entry['status']]} {entry['source_id']}  {rev}  {reason}".rstrip())
    if report.get('run_url'):
        lines.append(f"运行：{report['run_url']}")
    text = '\n'.join(lines)
    suffix = '\n…（截断，详见 Run Summary）'
    if len(text) > limit:
        text = text[:max(limit - len(suffix), 0)] + suffix
    return text


def should_notify(report: dict, *, committed: bool = False, success_enabled: bool = True) -> bool:
    statuses = [entry['status'] for entry in report['sources']]
    if 'failed' in statuses or 'shrunk' in statuses:
        return True
    if committed:
        return True
    return success_enabled and statuses.count('updated') > 0


def _derive_run_url(env: dict) -> str | None:
    server, repo, run_id = env.get('GITHUB_SERVER_URL'), env.get('GITHUB_REPOSITORY'), env.get('GITHUB_RUN_ID')
    if server and repo and run_id:
        return f'{server}/{repo}/actions/runs/{run_id}'
    return None


def _cmd_notify(args, *, urlopen=None, env=None) -> int:
    env = env if env is not None else os.environ
    urlopen = urlopen or urllib.request.urlopen
    try:
        report = json.loads(Path(args.report).read_text(encoding='utf-8'))
    except (OSError, ValueError) as exc:
        print(f'ERROR: report unreadable: {exc}', file=sys.stderr)
        return 1
    if not isinstance(report.get('sources'), list):
        print('ERROR: report JSON has no sources list', file=sys.stderr)
        return 1
    markdown = Path(args.markdown).read_text(encoding='utf-8') if args.markdown else render_markdown(report)
    run_url = args.run_url or _derive_run_url(env) or report.get('run_url')
    report['run_url'] = run_url

    summary_path = env.get('GITHUB_STEP_SUMMARY')
    if summary_path:
        try:
            with open(summary_path, 'a', encoding='utf-8') as handle:
                handle.write('\n' + markdown)
            print('notify: step summary written')
        except OSError as exc:
            print(f'notify: step summary write failed: {exc}', file=sys.stderr)

    token = env.get('GH_TOKEN') or env.get('GITHUB_TOKEN')
    repo = args.repo or env.get('GITHUB_REPOSITORY')
    if token and repo:
        try:
            results = sync_issues(GitHub(token, repo, urlopen), report, run_url)
            print('notify: issues created=%d commented=%d closed=%d' % (
                len(results['created']), len(results['commented']), len(results['closed'])))
        except (NotifyError, OSError, ValueError) as exc:
            print(f'notify: GitHub issue triage failed: {exc}', file=sys.stderr)
    else:
        print('notify: GH_TOKEN/GITHUB_REPOSITORY 未配置；跳过 Issue 三角', file=sys.stderr)

    kind = (env.get('DRIFT_NOTIFY_KIND') or '').strip().lower()
    webhook = (env.get('DRIFT_WEBHOOK_URL') or '').strip()
    chat_id = (env.get('DRIFT_CHAT_ID') or '').strip()
    success_enabled = (env.get('DRIFT_NOTIFY_ON_SUCCESS') or 'true').strip().lower() not in ('0', 'false', 'no', 'off')
    if should_notify(report, committed=env.get('ARCHIVE_COMMITTED') == '1', success_enabled=success_enabled):
        if kind and webhook:
            try:
                send(kind, webhook, render_push_text(report), chat_id, urlopen)
                print(f'notify: pushed via {kind}')
            except (NotifyError, OSError, ValueError) as exc:
                print(f'notify: chat push failed: {exc}', file=sys.stderr)
        else:
            print('notify: DRIFT_NOTIFY_KIND/DRIFT_WEBHOOK_URL 未配置；跳过聊天推送', file=sys.stderr)
    else:
        print('notify: 无失败/缩水且未产生归档提交；跳过推送', file=sys.stderr)
    return 0
