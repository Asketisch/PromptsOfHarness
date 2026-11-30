"""Offline tests for direct `@anthropic-ai/claude-code` npm & ELF `.bun` static extraction."""

import io
import json
from pathlib import Path
import struct
import tarfile
from tempfile import TemporaryDirectory
import unittest

from prompt_archive.claude_code_npm import (
    BUN_TRAILER,
    collect_npm_source,
    extract_claude_code_npm_from_blobs,
    parse_sdk_tools_dts,
    unpack_bun_js_modules,
)


def _build_synthetic_bun_elf(modules: list[tuple[str, bytes, int, int]]) -> bytes:
    """Construct a minimal ELF64 LE executable containing `.shstrtab` and `.bun` sections."""
    buf = bytearray()
    recs: list[tuple[int, int, int, int, int, int]] = []
    for name, content, enc, ldr in modules:
        n_off = len(buf)
        nb = name.encode('utf-8')
        buf.extend(nb)
        buf.append(0)
        c_off = len(buf)
        buf.extend(content)
        buf.append(0)
        recs.append((n_off, len(nb), c_off, len(content), enc, ldr))

    mod_off = len(buf)
    for n_off, n_len, c_off, c_len, enc, ldr in recs:
        buf.extend(struct.pack('<IIIIIIIIIIIIBBBB', n_off, n_len, c_off, c_len, 0, 0, 0, 0, 0, 0, 0, 0, enc, ldr, 1, 0))
    mod_len = len(buf) - mod_off
    argv_off = len(buf)
    byte_count = argv_off + 32
    buf.extend(struct.pack('<QIIIIII', byte_count, mod_off, mod_len, 0, argv_off, 0, 0x3BFF))
    buf.extend(BUN_TRAILER)
    bun_sec = struct.pack('<Q', len(buf)) + bytes(buf)

    shstr = b'\x00.shstrtab\x00.bun\x00'
    # ELF64 header (64 bytes) followed by shstr + bun_sec + 3 section headers (64 bytes each)
    ehdr_size = 64
    shstr_off = ehdr_size
    bun_off = shstr_off + len(shstr)
    shoff = bun_off + len(bun_sec)

    e_ident = b'\x7fELF\x02\x01\x01' + b'\x00' * 9
    ehdr = e_ident + struct.pack('<HHIQQQIHHHHHH', 2, 0x3E, 1, 0, 0, shoff, 0, ehdr_size, 0, 0, 64, 3, 1)
    sh0 = struct.pack('<IIQQQQIIQQ', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)
    sh1 = struct.pack('<IIQQQQIIQQ', 1, 3, 0, 0, shstr_off, len(shstr), 0, 0, 1, 0)
    sh2 = struct.pack('<IIQQQQIIQQ', shstr.index(b'.bun'), 1, 2, 0, bun_off, len(bun_sec), 0, 0, 8, 0)
    return ehdr + shstr + bun_sec + sh0 + sh1 + sh2


SAMPLE_SDK_DTS = """
export type ToolInputSchemas =
  | BashInput
  | FileReadInput;
export type ToolOutputSchemas =
  | BashOutput
  | FileReadOutput;

export interface BashInput {
  /**
   * Shell command to run
   */
  command: string;
  /**
   * Optional timeout
   */
  timeout?: number;
}

export interface FileReadInput {
  /**
   * Absolute path
   */
  file_path: string;
}

export interface BashOutput {
  stdout: string;
  stderr: string;
  interrupted: boolean;
}

export type FileReadOutput =
  | {
      type: "text";
      file: { filePath: string; content: string };
    };
"""


class ClaudeCodeNpmTests(unittest.TestCase):
    def test_unpacks_elf_bun_section_without_executing_and_skips_non_js_assets(self):
        js_chunk = b'var x = "This is the git status reminder for developers working carefully. You should always inspect files safely before modifying any code in the workspace.";'
        asset_chunk = b'\x89PNG\r\n\x1a\n'
        elf = _build_synthetic_bun_elf([
            ('/$bunfs/root/chunk-main.js', js_chunk, 1, 1),
            ('/$bunfs/root/logo.png', asset_chunk, 0, 5),
        ])
        modules = unpack_bun_js_modules(elf)
        self.assertEqual(len(modules), 1)
        self.assertEqual(modules[0][0], '/$bunfs/root/chunk-main.js')
        self.assertIn('git status reminder', modules[0][1])

    def test_parses_sdk_tools_input_and_output_schemas(self):
        specs = parse_sdk_tools_dts(SAMPLE_SDK_DTS)
        by_name = {s.tool: s for s in specs}
        self.assertEqual(set(by_name), {'Bash', 'Read'})
        bash = by_name['Bash']
        self.assertEqual(bash.output_contract, 'structured-output-schema')
        self.assertEqual([p.name for p in bash.input_params], ['command', 'timeout'])
        self.assertTrue(bash.input_params[0].required)
        self.assertFalse(bash.input_params[1].required)
        self.assertIn('export interface BashOutput', bash.raw_output_schema)
        self.assertIn('export type FileReadOutput =\n  | {', by_name['Read'].raw_output_schema)

    def test_extracts_subagents_fragments_reminders_filters_noise_and_runs_offline_cache(self):
        js_src = (
            'const _shim = `(() => { Object.freeze(globalThis); return "You are ignored bundle shim. Should never pass."; })()`;\n'
            'const _b64 = "AGFzbQEAAAABCAYAAABgAX8AIAN/fwF/YAF/AX9gAn9/AX8DAQAAAA==";\n'
            'const gitRem = "This is the git status output captured at start.";\n'
            'function spr(){return `You are a file search specialist for Claude Code. Always remain read-only.\n'
            'Do not edit files anywhere in the workspace cleanly. Use ${toolA} cleanly.\n' + ('x ' * 260) + '`;}\n'
            'var VN={agentType:"Explore",whenToUse:"Fast search specialist for locating code safely in repos.",'
            'disallowedTools:[wt,st,Ft],source:"built-in",model:"inherit",getSystemPrompt:()=>spr()};\n'
            'const frag = `You are a careful software engineering assistant working in the repository. '
            'You must read target files thoroughly before writing changes, verify behavior using tests, '
            'and preserve existing contracts carefully across ${envName}. '
            'Never skip validation when modifying schemas or CLI behavior. Always report factual results cleanly. '
            + 'End of coding rules and verification constraints for reliable operation.`;\n'
        ).encode('utf-8')
        elf = _build_synthetic_bun_elf([('/$bunfs/root/chunk-core.js', js_src, 0, 1)])
        recs = extract_claude_code_npm_from_blobs(
            sdk_tools_bytes=SAMPLE_SDK_DTS.encode('utf-8'),
            binary_or_js_bytes=elf,
            version='2.1.332',
        )
        by_key = {(r['category'], r['rel_path']): r for r in recs}
        self.assertIn(('tools', 'bash.md'), by_key)
        self.assertIn(('tools', 'read.md'), by_key)
        self.assertIn(('subagents', 'explore/prompt.md'), by_key)
        cfg = by_key[('subagents', 'explore/tool-config.md')]['text']
        self.assertIn('`wt`, `st`, `Ft`', cfg)
        self.assertTrue(any(k[0] == 'system-prompts' and k[1].startswith('reminders/') for k in by_key))
        self.assertTrue(any(k[0] == 'system-prompts' and k[1].startswith('fragments/') for k in by_key))
        all_txt = '\n'.join(r['text'] for r in recs)
        self.assertNotIn('Object.freeze', all_txt)
        self.assertNotIn('AGFzbQ', all_txt)

        # Exercise offline tarball cache reader (`collect_npm_source`)
        with TemporaryDirectory() as tmp:
            cache = Path(tmp)
            with tarfile.open(cache / 'wrapper.tgz', 'w:gz') as tf:
                ti = tarfile.TarInfo('package/sdk-tools.d.ts')
                data = SAMPLE_SDK_DTS.encode('utf-8')
                ti.size = len(data)
                tf.addfile(ti, io.BytesIO(data))
            with tarfile.open(cache / 'linux-x64.tgz', 'w:gz') as tf:
                ti = tarfile.TarInfo('package/claude')
                ti.size = len(elf)
                tf.addfile(ti, io.BytesIO(elf))
            (cache / 'meta.json').write_text(json.dumps({
                'main': {'version': '2.1.332', 'dist': {'shasum': 'abcdef1234567890'}},
                'linux_x64': {'dist': {'shasum': '99999999'}},
            }), encoding='utf-8')
            bundle = collect_npm_source({
                'id': 'claude-code-npm',
                'vendor': 'Anthropic',
                'repo': 'https://github.com/anthropics/claude-code',
                'kind': 'third-party',
                'license': 'Proprietary',
                'transport': 'npm',
                'local': 'claude-code-npm',
                'rules': [],
            }, cache, fetch_remote=False)
            self.assertEqual(bundle['commit'], 'npm-2.1.332-abcdef123456')
            self.assertEqual((bundle['tv'], bundle['th']), ('Anthropic', 'claude-code'))
            self.assertTrue(any(r['category'] == 'tools' and r['name'] == 'bash' for r in bundle['records']))


if __name__ == '__main__':
    unittest.main()
