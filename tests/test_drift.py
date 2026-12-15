"""Offline tests for the upstream drift report builder."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from prompt_archive import drift
from prompt_archive.manifest import dump_manifest


def _sha(text: str) -> str:
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def _file(path: str, text: str, source_path: str = 'up.md') -> dict:
    return {'path': path, 'category': 'system-prompts', 'source_path': source_path,
            'sha256': _sha(text), 'bytes': len(text.encode('utf-8'))}


def _harness(hid: str, files: dict[str, str], rules: list[dict] | None = None,
             candidates: list[str] | None = None) -> dict:
    return {'id': hid, 'source_id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo',
            'kind': 'official', 'license': 'MIT', 'commit': 'a' * 40,
            'default_branch': 'main', 'checked_out_branch': 'main',
            'notes': [], 'rules': rules or [], 'unclassified_candidates': candidates or [],
            'files': [_file(p, t) for p, t in sorted(files.items())]}


def _manifest(sources: list[dict]) -> dict:
    return {'format_version': 2, 'sources': sources}


def _source_entry(sid: str, commit: str, harnesses: list[dict], **extra) -> dict:
    entry = dict(harnesses[0])
    entry.update({'id': harnesses[0].get('id', sid), 'source_id': sid, 'commit': commit})
    entry.update(extra)
    return entry


def _harness_with(sid: str, commit: str, hid: str, files: dict[str, str],
                  rules: list[dict] | None = None, candidates: list[str] | None = None) -> dict:
    entry = _harness(hid, files, rules, candidates)
    entry['source_id'] = sid
    entry['commit'] = commit
    return entry


class CommitHelpersTests(unittest.TestCase):
    def test_short_commit_handles_git_and_npm_pins(self):
        self.assertEqual(drift.short_commit('a' * 40), 'a' * 12)
        self.assertEqual(drift.short_commit('npm-2.1.346-8d51ab5fa688'), 'npm-2.1.346-8d51ab5fa688')
        self.assertEqual(drift.short_commit(None), '?')

    def test_compare_url_git_and_npm(self):
        url = drift.compare_url('https://github.com/openai/codex', 'a' * 40, 'b' * 40)
        self.assertEqual(url, 'https://github.com/openai/codex/compare/aaaaaaaaaaaa...bbbbbbbbbbbb')
        npm = drift.compare_url('https://github.com/anthropics/claude-code',
                                'npm-2.1.346-8d51ab5fa688', 'npm-2.1.347-9c52cd6fa701')
        self.assertEqual(npm, 'https://www.npmjs.com/package/@anthropic-ai/claude-code/v/2.1.347')
        self.assertIsNone(drift.compare_url('https://github.com/o/demo', 'a' * 40, 'a' * 40))
        self.assertIsNone(drift.compare_url('https://github.com/o/demo', None, None))


class ParseErrorLogTests(unittest.TestCase):
    def test_parses_wrapper_error_line(self):
        log = ('Extracting codex...\n'
               '  2 harness target(s), 10 record(s), 3 unclassified candidates\n'
               'ERROR: codex (https://github.com/openai/codex, commit abcdef1234567890): '
               'Codex scenario renderer evidence needs review: codex-rs/prompts/src/model_messages.rs\n')
        errors = drift.parse_error_log(log)
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0]['label'], 'codex')
        self.assertEqual(errors[0]['repo'], 'https://github.com/openai/codex')
        self.assertEqual(errors[0]['commit'], 'abcdef1234567890')
        self.assertIn('needs review', errors[0]['message'])

    def test_infers_source_from_extracting_line_when_wrapper_missing(self):
        log = ('Extracting minimax-code...\n'
               'ERROR: Unreviewed MiniMax composition evidence: packages/local-runtime-v2/x.ts\n')
        errors = drift.parse_error_log(log)
        self.assertEqual(errors[0]['label'], 'minimax-code')
        self.assertIsNone(errors[0]['repo'])
        self.assertIn('Unreviewed MiniMax', errors[0]['message'])

    def test_last_error_wins_and_non_errors_ignored(self):
        log = ('Extracting a...\nERROR: first (https://github.com/o/a, commit ' + 'a' * 40 + '): one\n'
               'Extracting b...\nERROR: b (https://github.com/o/b, commit ' + 'b' * 40 + '): two\n'
               'INFO: not an error\n')
        errors = drift.parse_error_log(log)
        # Wrapper-formatted labels are authoritative; inference only fills bare `ERROR:` lines.
        self.assertEqual([e['label'] for e in errors], ['first', 'b'])
        self.assertEqual(errors[-1]['message'], 'two')


class PinHintTests(unittest.TestCase):
    def test_pin_location_maps_paths(self):
        self.assertEqual(drift.pin_location('codex-rs/prompts/src/model_messages.rs'),
                         'prompt_archive/scenarios_a.py (RENDERER_EVIDENCE)')
        self.assertEqual(drift.pin_location('apps/zcode-cli/packages/core/src/a.ts'),
                         'prompt_archive/assembled_a.py (ZCODE_EVIDENCE)')
        self.assertIsNone(drift.pin_location('unrelated/path.ts'))

    def test_new_hash_hint_fetches_and_hashes(self):
        calls = []

        def fake_fetch(url):
            calls.append(url)
            return b'new upstream bytes'

        hint = drift.new_hash_hint('Codex scenario renderer evidence needs review: codex-rs/prompts/src/model_messages.rs',
                                   'b' * 40, 'https://github.com/openai/codex', fake_fetch)
        self.assertEqual(calls, [f'https://raw.githubusercontent.com/openai/codex/{"b" * 40}/codex-rs/prompts/src/model_messages.rs'])
        self.assertEqual(hint['sha256'], _sha('new upstream bytes'))
        self.assertEqual(hint['pin_location'], 'prompt_archive/scenarios_a.py (RENDERER_EVIDENCE)')

    def test_new_hash_hint_reports_fetch_failure(self):
        def failing_fetch(url):
            raise OSError('network down')

        hint = drift.new_hash_hint('... needs review: some/path.rs', 'b' * 40,
                                   'https://github.com/openai/codex', failing_fetch)
        self.assertIsNone(hint['sha256'])
        self.assertIn('抓取失败', hint['error'])

    def test_new_hash_hint_without_message_returns_none(self):
        self.assertIsNone(drift.new_hash_hint('unrelated failure', 'b' * 40,
                                              'https://github.com/openai/codex', lambda url: b''))


class DiffHarnessTests(unittest.TestCase):
    def test_unchanged_when_identical(self):
        files = {'a.md': 'hello', 'b.md': 'world'}
        rules = [{'category': 'tools', 'patterns': ['x'], 'count': 2}]
        diff = drift.diff_harness(_harness('demo', files, rules, ['c1.md']),
                                  _harness('demo', files, rules, ['c1.md']))
        self.assertEqual(diff['status'], 'unchanged')
        self.assertEqual(diff['added'], [])
        self.assertEqual(diff['removed'], [])

    def test_updated_on_content_change_and_additions(self):
        old = _harness('demo', {'a.md': 'hello'})
        new = _harness('demo', {'a.md': 'hello changed', 'new.md': 'new'})
        diff = drift.diff_harness(old, new)
        self.assertEqual(diff['status'], 'updated')
        self.assertEqual(diff['changed'], ['a.md'])
        self.assertEqual(diff['added'], ['new.md'])

    def test_shrunk_on_removed_files_and_rule_drops(self):
        old = _harness('demo', {'a.md': 'x', 'b.md': 'y', 'c.md': 'z'},
                       [{'category': 'tools', 'patterns': ['x'], 'count': 5}])
        new = _harness('demo', {'a.md': 'x'},
                       [{'category': 'tools', 'patterns': ['x'], 'count': 2}])
        diff = drift.diff_harness(old, new)
        self.assertEqual(diff['status'], 'shrunk')
        self.assertEqual(diff['removed'], ['b.md', 'c.md'])
        self.assertEqual(diff['rule_drops'], [{'category': 'tools', 'before': 5, 'after': 2}])

    def test_shrunk_on_byte_drop(self):
        old = _harness('demo', {'big.md': 'x' * 1000})
        new = _harness('demo', {'big.md': 'x' * 100})
        diff = drift.diff_harness(old, new)
        self.assertEqual(diff['status'], 'shrunk')
        self.assertEqual(diff['byte_drops'], [{'path': 'big.md', 'before': 1000, 'after': 100}])

    def test_addition_outweighing_removal_is_not_shrunk(self):
        old = _harness('demo', {'a.md': 'x'})
        new = _harness('demo', {'a.md': 'x', 'b.md': 'y', 'c.md': 'z'})
        self.assertEqual(drift.diff_harness(old, new)['status'], 'updated')


class IndexManifestTests(unittest.TestCase):
    def test_indexes_sources_and_extra_sources(self):
        primary = _source_entry('codex', 'a' * 40, [_harness('codex', {'a.md': 'x'})])
        primary['extra_sources'] = [{'id': 'leaks', 'repo': 'https://github.com/a/leaks', 'commit': 'c' * 40}]
        index = drift.index_manifest(_manifest([primary]))
        self.assertIn('codex', index)
        self.assertIn('leaks', index)
        self.assertEqual(index['codex']['commits'], {'a' * 40})
        self.assertEqual(index['leaks']['commits'], {'c' * 40})


def _fake_probe_map(commits: dict[str, str], errors: dict[str, str] | None = None) -> object:
    errors = errors or {}

    def probe(sources, *, run_git, fetch_bytes):
        return {sid: ({'commit': commit, 'error': None, 'npm_package': ''} if sid in commits
                      else {'commit': None, 'error': errors.get(sid, 'not configured'), 'npm_package': ''})
                for sid, commit in commits.items()} | {
            sid: {'commit': None, 'error': errors[sid], 'npm_package': ''} for sid in errors}

    return probe


class BuildReportOnlineTests(unittest.TestCase):
    def _baseline(self):
        return _manifest([_harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})])

    def test_updated_when_remote_commit_moves(self):
        report = drift.build_report(
            self._baseline(), None,
            [{'id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
              'license': 'MIT', 'rules': [], 'transport': 'git'}],
            None,
            fetch_bytes=lambda url: b'{}',
            run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
        self.assertEqual(report['mode'], 'online')
        self.assertEqual(report['summary']['updated'], 1)
        entry = report['sources'][0]
        self.assertEqual(entry['status'], 'updated')
        self.assertEqual(entry['new_commit'], 'b' * 40)
        self.assertIn('/compare/', entry['compare_url'])

    def test_unchanged_when_remote_commit_still(self):
        report = drift.build_report(
            self._baseline(), None,
            [{'id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
              'license': 'MIT', 'rules': [], 'transport': 'git'}],
            None,
            fetch_bytes=lambda url: b'{}',
            run_git=lambda *args: 'a' * 40 + '\trefs/heads/main\n')
        self.assertEqual(report['summary']['unchanged'], 1)

    def test_probe_failure_marks_unknown(self):
        report = drift.build_report(
            self._baseline(), None,
            [{'id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
              'license': 'MIT', 'rules': [], 'transport': 'git'}],
            None,
            fetch_bytes=lambda url: b'{}',
            run_git=None)  # run_git None -> probe must fail for git transport
        self.assertEqual(report['summary']['unknown'], 1)
        self.assertIn('远端探测失败', report['sources'][0]['error']['message'])

    def test_npm_probe_resolves_latest(self):
        meta = json.dumps({'version': '2.2.0', 'dist': {'shasum': 'f' * 40}})
        report = drift.build_report(
            _manifest([_harness_with('claude-code-npm', 'npm-2.1.346-8d51ab5fa688', 'claude-code',
                                     {'a.md': 'x'})]),
            None,
            [{'id': 'claude-code-npm', 'vendor': 'Anthropic', 'repo': 'https://github.com/anthropics/claude-code',
              'kind': 'third-party', 'license': 'MIT', 'rules': [], 'transport': 'npm',
              'npm_package': '@anthropic-ai/claude-code'}],
            None,
            fetch_bytes=lambda url: meta.encode('utf-8'),
            run_git=lambda *args: (_ for _ in ()).throw(AssertionError('git must not be called')))
        self.assertEqual(report['summary']['updated'], 1)
        entry = report['sources'][0]
        self.assertEqual(entry['new_commit'], 'npm-2.2.0-ffffffffffff')
        self.assertIn('npmjs.com/package/@anthropic-ai/claude-code/v/2.2.0', entry['compare_url'])

    def test_extractor_failure_overrides_probe_status(self):
        log = ('Extracting demo...\n'
               'ERROR: demo (https://github.com/o/demo, commit b' + 'b' * 39 + '): '
               'Codex scenario renderer evidence needs review: codex-rs/prompts/src/model_messages.rs\n')
        calls = []

        def fetch(url):
            calls.append(url)
            return b'upstream bytes'

        report = drift.build_report(
            self._baseline(), None,
            [{'id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
              'license': 'MIT', 'rules': [], 'transport': 'git'}],
            log,
            fetch_bytes=fetch,
            run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
        self.assertEqual(report['summary']['failed'], 1)
        entry = report['sources'][0]
        self.assertEqual(entry['status'], 'failed')
        self.assertIn('needs review', entry['error']['message'])
        self.assertEqual(entry['error']['needs_review']['sha256'], _sha('upstream bytes'))
        self.assertEqual(len(calls), 1)


class BuildReportOfflineTests(unittest.TestCase):
    def test_offline_diff_catches_shrinkage(self):
        old = _manifest([_harness_with('demo', 'a' * 40, 'demo',
                                       {'a.md': 'x', 'b.md': 'y', 'c.md': 'z'},
                                       [{'category': 'tools', 'patterns': ['x'], 'count': 5}])])
        new = _manifest([_harness_with('demo', 'b' * 40, 'demo',
                                       {'a.md': 'x'},
                                       [{'category': 'tools', 'patterns': ['x'], 'count': 2}])])
        report = drift.build_report(old, new, [], None)
        self.assertEqual(report['mode'], 'offline')
        self.assertEqual(report['summary']['shrunk'], 1)
        entry = report['sources'][0]
        harness = entry['harnesses'][0]
        self.assertEqual(harness['removed'], ['b.md', 'c.md'])
        self.assertEqual(harness['rule_drops'], [{'category': 'tools', 'before': 5, 'after': 2}])

    def test_offline_diff_updated_and_unchanged(self):
        old = _manifest([_harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})])
        same = _manifest([_harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})])
        moved = _manifest([_harness_with('demo', 'b' * 40, 'demo', {'a.md': 'x', 'fresh.md': 'f'})])
        self.assertEqual(drift.build_report(old, same, [], None)['summary']['unchanged'], 1)
        self.assertEqual(drift.build_report(old, moved, [], None)['summary']['updated'], 1)

    def test_offline_mode_skips_probing(self):
        old = _manifest([_harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})])
        new = _manifest([_harness_with('demo', 'b' * 40, 'demo', {'a.md': 'x changed'})])

        def no_probe(*args, **kwargs):
            raise AssertionError('offline mode must not probe remotes')

        report = drift.build_report(old, new, [], None, fetch_bytes=no_probe, run_git=no_probe)
        self.assertEqual(report['mode'], 'offline')
        self.assertEqual(report['summary']['updated'], 1)


class RenderMarkdownTests(unittest.TestCase):
    def test_renders_table_and_details(self):
        report = drift.build_report(
            _manifest([_harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})]),
            None,
            [{'id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
              'license': 'MIT', 'rules': [], 'transport': 'git'}],
            None,
            fetch_bytes=lambda url: b'{}',
            run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
        text = drift.render_markdown(report)
        self.assertIn('# 上游变更报告（online）', text)
        self.assertIn('| 🔴', text) if report['summary']['failed'] else self.assertIn('🟢 `updated`', text)
        self.assertIn('/compare/', text)
        self.assertIn('## 需要关注的来源', text)

    def test_renders_repin_hint(self):
        log = ('Extracting demo...\n'
               'ERROR: demo (https://github.com/o/demo, commit ' + 'b' * 40 + '): '
               'Codex scenario renderer evidence needs review: codex-rs/prompts/src/model_messages.rs\n')
        report = drift.build_report(
            _manifest([_harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})]),
            None,
            [{'id': 'demo', 'vendor': 'V', 'repo': 'https://github.com/o/demo', 'kind': 'official',
              'license': 'MIT', 'rules': [], 'transport': 'git'}],
            log,
            fetch_bytes=lambda url: b'upstream bytes',
            run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
        text = drift.render_markdown(report)
        self.assertIn('重钉提示', text)
        self.assertIn('scenarios_a.py (RENDERER_EVIDENCE)', text)


class CmdDriftTests(unittest.TestCase):
    def test_writes_json_and_markdown(self):
        import argparse

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            baseline = tmp_path / 'baseline.md'
            baseline.write_text(dump_manifest(_manifest([
                _harness_with('demo', 'a' * 40, 'demo', {'a.md': 'x'})])), encoding='utf-8')
            out_json = tmp_path / 'report.json'
            out_md = tmp_path / 'report.md'
            args = argparse.Namespace(
                baseline=baseline, current=None, log=None, config_dir=tmp_path / 'missing-config',
                json=out_json, markdown=out_md)

            rc = drift._cmd_drift(args, fetch_bytes=lambda url: b'{}',
                                  run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
            self.assertEqual(rc, 0)
            report = json.loads(out_json.read_text(encoding='utf-8'))
            self.assertEqual(report['summary']['updated'], 1)
            self.assertIn('# 上游变更报告（online）', out_md.read_text(encoding='utf-8'))

    def test_baseline_missing_reported_in_notes(self):
        import argparse

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            out_json = tmp_path / 'report.json'
            args = argparse.Namespace(
                baseline=tmp_path / 'nope.md', current=None, log=None,
                config_dir=tmp_path / 'missing-config', json=out_json, markdown=None)

            rc = drift._cmd_drift(args, fetch_bytes=lambda url: b'{}',
                                  run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
            self.assertEqual(rc, 0)
            report = json.loads(out_json.read_text(encoding='utf-8'))
            self.assertTrue(any('baseline' in note for note in report['notes']))

    def test_unreadable_current_degrades_to_online(self):
        import argparse

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            out_json = tmp_path / 'report.json'
            args = argparse.Namespace(
                baseline=tmp_path / 'nope.md', current=tmp_path / 'broken.md', log=None,
                config_dir=tmp_path / 'missing-config', json=out_json, markdown=None)
            (tmp_path / 'broken.md').write_text('not a manifest', encoding='utf-8')

            rc = drift._cmd_drift(args, fetch_bytes=lambda url: b'{}',
                                  run_git=lambda *args: 'b' * 40 + '\trefs/heads/main\n')
            self.assertEqual(rc, 0)
            report = json.loads(out_json.read_text(encoding='utf-8'))
            self.assertEqual(report['mode'], 'online')
            self.assertTrue(any('current' in note for note in report['notes']))


if __name__ == '__main__':
    unittest.main()
