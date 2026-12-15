"""Offline tests for the drift notification dispatcher."""
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request

from prompt_archive import notify


class _Response:
    def __init__(self, body: bytes = b'{}'):
        self._body = body

    def read(self) -> bytes:
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class RecordingOpener:
    """Fake urlopen recording requests; returns canned responses."""

    def __init__(self, routes: dict[str, object] | None = None, fail_paths: tuple[str, ...] = ()):
        self.requests: list[tuple[str, str, bytes]] = []
        self.routes = routes or {}
        self.fail_paths = fail_paths

    def __call__(self, req, timeout=None):
        url = req.full_url if isinstance(req, Request) else str(req)
        body = req.data if isinstance(req, Request) else b''
        self.requests.append((req.get_method() if isinstance(req, Request) else 'GET', url, body))
        for path in self.fail_paths:
            if path in url:
                raise HTTPError(url, 500, 'boom', {}, io.BytesIO(b'server error'))
        route = self.routes.get(url)
        if route is not None:
            return _Response(json.dumps(route).encode('utf-8'))
        if req.get_method() == 'GET' and '/issues?' in url:
            return _Response(b'[]')
        return _Response()

    def bodies(self, url_part: str) -> list[dict]:
        return [json.loads(body) for method, url, body in self.requests if url_part in url and body]


def _failed_entry(sid: str = 'demo', message: str = 'evidence needs review: some/path.rs') -> dict:
    return {'source_id': sid, 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
            'status': 'failed', 'old_commit': 'a' * 40, 'new_commit': 'b' * 40,
            'compare_url': 'https://github.com/o/demo/compare/aaaaaaaaaaaa...bbbbbbbbbbbb',
            'error': {'message': message, 'commit': 'b' * 40, 'needs_review': None},
            'harnesses': []}


def _report(entries: list[dict], mode: str = 'online', notes: list[str] | None = None) -> dict:
    summary = {status: 0 for status in ('failed', 'shrunk', 'updated', 'unchanged', 'unknown')}
    for entry in entries:
        summary[entry['status']] += 1
    return {'generated_at': '2026-12-15T00:00:00Z', 'mode': mode, 'run_url': None,
            'summary': summary, 'notes': notes or [], 'sources': entries}


class ShortReasonTests(unittest.TestCase):
    def test_failed_reason_from_error(self):
        self.assertEqual(notify.short_reason(_failed_entry()), 'evidence needs review: some/path.rs')

    def test_shrunk_reason_lists_rule_drops(self):
        entry = {'source_id': 'demo', 'status': 'shrunk', 'error': None,
                 'harnesses': [{'id': 'demo', 'status': 'shrunk', 'rule_drops': [
                     {'category': 'tools', 'before': 5, 'after': 2}],
                     'removed': ['x.md', 'y.md'], 'byte_drops': []}]}
        text = notify.short_reason(entry)
        self.assertIn('tools 5→2', text)
        self.assertIn('移除 2 个文件', text)


class IssueBodyTests(unittest.TestCase):
    def test_body_contains_compare_and_repin_hint(self):
        entry = _failed_entry()
        entry['error']['needs_review'] = {
            'path': 'codex-rs/prompts/src/model_messages.rs', 'pin_location': 'scenarios_a.py',
            'sha256': 'f' * 64, 'url': 'https://raw.githubusercontent.com/o/demo/b/../path', 'error': None}
        body = notify.issue_body(entry, 'https://run/url')
        self.assertIn('https://github.com/o/demo/compare/', body)
        self.assertIn('新 sha256', body)
        self.assertIn('https://run/url', body)


class SyncIssuesTests(unittest.TestCase):
    def _setup(self, opener: RecordingOpener):
        gh = notify.GitHub('token-1', 'owner/repo', urlopen=opener)
        return gh

    def test_creates_drift_issue_for_failure(self):
        opener = RecordingOpener()
        results = notify.sync_issues(self._setup(opener), _report([_failed_entry()]), 'https://run/url')
        self.assertEqual(len(results['created']), 1)
        issue_calls = [body for _, url, body in opener.requests if url.endswith('/issues') and body]
        payload = json.loads(issue_calls[0])
        self.assertTrue(payload['title'].startswith('[drift] demo:'))
        self.assertEqual(payload['labels'], [notify.LABEL])

    def test_comments_on_existing_issue_with_same_title(self):
        title = '[drift] demo: evidence needs review: some/path.rs'
        opener = RecordingOpener(routes={
            'https://api.github.com/repos/owner/repo/issues?state=open&labels=upstream-drift&per_page=100&page=1':
                [{'number': 7, 'title': title, 'state': 'open'}]})
        results = notify.sync_issues(self._setup(opener), _report([_failed_entry()]), 'https://run/url')
        self.assertEqual(results['created'], [])
        self.assertEqual(len(results['commented']), 1)
        comments = opener.bodies('issues/7/comments')
        self.assertEqual(len(comments), 1)
        self.assertIn('对比', comments[0]['body'])

    def test_closes_resolved_drift_issues_after_healthy_run(self):
        opener = RecordingOpener(routes={
            'https://api.github.com/repos/owner/repo/issues?state=open&labels=upstream-drift&per_page=100&page=1':
                [{'number': 9, 'title': '[drift] demo: old failure', 'state': 'open'},
                 {'number': 10, 'title': '[suspect] demo: shrinkage', 'state': 'open'}]})
        healthy = _report([{'source_id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo',
                            'kind': 'official', 'status': 'updated', 'old_commit': 'a' * 40,
                            'new_commit': 'c' * 40, 'compare_url': None, 'error': None, 'harnesses': []}],
                          mode='offline')
        results = notify.sync_issues(self._setup(opener), healthy, 'https://run/url')
        self.assertEqual(results['closed'], ['[drift] demo: old failure'])
        patched = [json.loads(body) for method, url, body in opener.requests
                   if method == 'PATCH' and 'issues/9' in url]
        self.assertEqual(patched, [{'state': 'closed'}])
        # [suspect] issue must remain untouched.
        self.assertFalse(any(method == 'PATCH' and 'issues/10' in url
                             for method, url, body in opener.requests))

    def test_keeps_drift_issue_open_while_still_failing(self):
        opener = RecordingOpener(routes={
            'https://api.github.com/repos/owner/repo/issues?state=open&labels=upstream-drift&per_page=100&page=1':
                [{'number': 9, 'title': '[drift] demo: still broken', 'state': 'open'}]})
        # Same-title failure comments instead of closing; different-title failure closes nothing.
        results = notify.sync_issues(self._setup(opener), _report([_failed_entry(message='still broken')]), None)
        self.assertEqual(results['closed'], [])
        self.assertEqual(len(results['commented']), 1)

    def test_no_issues_without_failures_or_shrinkage(self):
        opener = RecordingOpener()
        healthy = _report([{'source_id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo',
                            'kind': 'official', 'status': 'updated', 'old_commit': 'a' * 40,
                            'new_commit': 'c' * 40, 'compare_url': None, 'error': None, 'harnesses': []}])
        results = notify.sync_issues(self._setup(opener), healthy, None)
        self.assertEqual(results, {'created': [], 'commented': [], 'closed': []})


class SendTests(unittest.TestCase):
    def test_feishu_payload_shape(self):
        opener = RecordingOpener()
        notify.send('feishu', 'https://open.feishu.cn/hook/x', 'hello', urlopen=opener)
        payload = opener.bodies('open.feishu.cn')[0]
        self.assertEqual(payload['msg_type'], 'text')
        self.assertEqual(payload['content']['text'], 'hello')

    def test_wecom_payload_shape(self):
        opener = RecordingOpener()
        notify.send('wecom', 'https://qyapi.weixin.qq.com/hook', 'hello', urlopen=opener)
        payload = opener.bodies('qyapi.weixin.qq.com')[0]
        self.assertEqual(payload['msgtype'], 'text')
        self.assertEqual(payload['text']['content'], 'hello')

    def test_telegram_requires_chat_id(self):
        with self.assertRaises(notify.NotifyError):
            notify.send('telegram', 'https://api.telegram.org/x', 'hello', '', urlopen=RecordingOpener())
        opener = RecordingOpener()
        notify.send('telegram', 'https://api.telegram.org/x', 'hello', '42', urlopen=opener)
        payload = opener.bodies('api.telegram.org')[0]
        self.assertEqual(payload['chat_id'], '42')
        self.assertEqual(payload['text'], 'hello')

    def test_bark_payload_shape(self):
        opener = RecordingOpener()
        notify.send('bark', 'https://api.day.app/key', 'hello', urlopen=opener)
        payload = opener.bodies('api.day.app')[0]
        self.assertEqual(payload['body'], 'hello')
        self.assertEqual(payload['group'], 'Prompts-Art')

    def test_unknown_kind_raises(self):
        with self.assertRaises(notify.NotifyError):
            notify.send('slack', 'https://hooks/x', 'hello', urlopen=RecordingOpener())

    def test_http_error_is_wrapped(self):
        opener = RecordingOpener(fail_paths=('hooks/x',))
        with self.assertRaises(notify.NotifyError):
            notify.send('feishu', 'https://hooks/x', 'hello', urlopen=opener)


class RenderPushTextTests(unittest.TestCase):
    def test_lists_non_unchanged_sources_and_truncates(self):
        report = _report([_failed_entry('demo'),
                          {'source_id': 'quiet', 'vendor': 'V', 'repo': 'https://github.com/o/q',
                           'kind': 'official', 'status': 'unchanged', 'old_commit': 'a' * 40,
                           'new_commit': 'a' * 40, 'compare_url': None, 'error': None, 'harnesses': []}])
        text = notify.render_push_text(report)
        self.assertIn('🔴 demo', text)
        self.assertNotIn('quiet', text)

    def test_truncation_respects_limit(self):
        entries = [_failed_entry(f'source-{i:03d}', message='x' * 60) for i in range(40)]
        text = notify.render_push_text(_report(entries), limit=600)
        self.assertLessEqual(len(text), 600)


class ShouldNotifyTests(unittest.TestCase):
    def test_notify_on_failed_or_shrunk(self):
        self.assertTrue(notify.should_notify(_report([_failed_entry()])))
        shrunk = _report([{'source_id': 'demo', 'status': 'shrunk', 'error': None,
                           'vendor': 'V', 'repo': 'r', 'kind': 'official', 'old_commit': None,
                           'new_commit': None, 'compare_url': None, 'harnesses': []}])
        self.assertTrue(notify.should_notify(shrunk))

    def test_success_only_notifies_when_enabled(self):
        healthy = _report([{'source_id': 'demo', 'vendor': 'V', 'repo': 'r', 'kind': 'official',
                            'status': 'updated', 'old_commit': 'a' * 40, 'new_commit': 'b' * 40,
                            'compare_url': None, 'error': None, 'harnesses': []}])
        self.assertTrue(notify.should_notify(healthy, committed=False, success_enabled=True))
        self.assertFalse(notify.should_notify(healthy, committed=False, success_enabled=False))
        self.assertTrue(notify.should_notify(healthy, committed=True, success_enabled=False))


class CmdNotifyTests(unittest.TestCase):
    def _write_report(self, tmp_path: Path, entries: list[dict]) -> Path:
        path = tmp_path / 'report.json'
        path.write_text(json.dumps(_report(entries)), encoding='utf-8')
        return path

    def test_writes_step_summary_and_skips_disabled_channels(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            report_path = self._write_report(tmp_path, [_failed_entry()])
            summary_path = tmp_path / 'summary.md'
            env = {'GITHUB_STEP_SUMMARY': str(summary_path)}
            stdin, _ = io.StringIO(), None
            rc = notify._cmd_notify(type('Args', (), {
                'report': report_path, 'markdown': None, 'repo': None, 'run_url': None}), env=env)
            self.assertEqual(rc, 0)
            self.assertIn('# 上游变更报告', summary_path.read_text(encoding='utf-8'))

    def test_issue_triage_runs_with_token(self):
        opener = RecordingOpener()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            report_path = self._write_report(tmp_path, [_failed_entry()])
            env = {'GH_TOKEN': 'tok', 'GITHUB_REPOSITORY': 'owner/repo'}
            rc = notify._cmd_notify(type('Args', (), {
                'report': report_path, 'markdown': None, 'repo': None, 'run_url': None}),
                urlopen=opener, env=env)
            self.assertEqual(rc, 0)
            created = [json.loads(body) for method, url, body in opener.requests
                       if url.endswith('/issues') and body]
            self.assertTrue(any(str(payload.get('title', '')).startswith('[drift]') for payload in created))

    def test_no_push_without_kind_and_webhook(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            report_path = self._write_report(tmp_path, [_failed_entry()])
            rc = notify._cmd_notify(type('Args', (), {
                'report': report_path, 'markdown': None, 'repo': None, 'run_url': None}), env={})
            self.assertEqual(rc, 0)

    def test_chat_push_sent_when_configured(self):
        opener = RecordingOpener()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            report_path = self._write_report(tmp_path, [_failed_entry()])
            env = {'DRIFT_NOTIFY_KIND': 'feishu', 'DRIFT_WEBHOOK_URL': 'https://hooks/x'}
            rc = notify._cmd_notify(type('Args', (), {
                'report': report_path, 'markdown': None, 'repo': None, 'run_url': None}),
                urlopen=opener, env=env)
            self.assertEqual(rc, 0)
            self.assertTrue(opener.bodies('hooks/x'))

    def test_success_run_without_commit_and_flag_off_pushes_nothing(self):
        opener = RecordingOpener()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            healthy = [{'source_id': 'demo', 'vendor': 'V', 'repo': 'r', 'kind': 'official',
                        'status': 'unchanged', 'old_commit': 'a' * 40, 'new_commit': 'a' * 40,
                        'compare_url': None, 'error': None, 'harnesses': []}]
            report_path = self._write_report(tmp_path, healthy)
            env = {'DRIFT_NOTIFY_KIND': 'feishu', 'DRIFT_WEBHOOK_URL': 'https://hooks/x',
                   'DRIFT_NOTIFY_ON_SUCCESS': 'false', 'ARCHIVE_COMMITTED': '0'}
            rc = notify._cmd_notify(type('Args', (), {
                'report': report_path, 'markdown': None, 'repo': None, 'run_url': None}),
                urlopen=opener, env=env)
            self.assertEqual(rc, 0)
            self.assertFalse(opener.requests)


if __name__ == '__main__':
    unittest.main()
