import hashlib
import unittest
from unittest.mock import patch

from prompt_archive import assembled_a


class AssembledPromptTests(unittest.TestCase):
    def test_zcode_keeps_message_boundaries_and_delivery_branches(self):
        identity_file = assembled_a.ZCODE_CONTEXT + 'sections/identity.ts'
        source = b'''export function buildHarnessBlock(flag = true) {
  const deliveryNotice = flag ? "System update." : "`User reminder.`";
  return ["# Harness", ` - ${deliveryNotice} Hook.`,].join("\\n");
}
'''
        entries = [
            {'category': 'system-prompts', 'name': name, 'text': text}
            for name, text in [
                ('cli-prefix-prompt', 'PREFIX'),
                ('default-agent-identity', 'IDENTITY'),
                ('security-notice', 'SECURITY'),
                ('communication-prompt', 'Communication'),
                ('pronouns-prompt', 'Pronouns'),
                ('action-caution-prompt', 'Action'),
                ('context-management-prompt', 'Context'),
                ('act-dont-rederive-prompt', 'Act'),
                ('finishing-work-prompt', 'Finish'),
                ('memory-notes-prompt', 'Memory'),
            ]
        ]
        with patch.object(assembled_a, 'ZCODE_EVIDENCE', {
            identity_file: hashlib.sha256(source).hexdigest(),
        }), patch.object(assembled_a, 'zcode_literals', return_value=entries):
            mcs, reminders = assembled_a.extract('zcode', {identity_file: source}.get, [])
        self.assertIn('`system[0]`\n\n````markdown\nPREFIX', mcs['text'])
        self.assertIn('`system[1]`\n\n````markdown\n\nIDENTITY\n\nSECURITY', mcs['text'])
        self.assertIn('# Harness\n - System update. Hook.', mcs['text'])
        self.assertIn('# Harness\n - `User reminder.` Hook.', reminders['text'])
        self.assertIn(
            '`system[2]`\n\n````markdown\n\n\nCommunication\n\nPronouns\n\nAction\n\n'
            'Context\n\nAct\n\nFinish\n\nMemory',
            mcs['text'],
        )
        self.assertIn(identity_file, mcs['evidence_paths'])

    def test_kimi_expands_verified_static_sections_in_place(self):
        p = assembled_a.KIMI_PROFILE
        blobs = {
            p + 'system.md': b'${product_name} ${reply_style_guide}${role_additional}${coding_section}A\n${delivering_work_section}B\n${organization_section}${agents_section}${skills_section}',
            p + 'profile-shared.ts': b'\n'.join((
                f"const {name} = 'VALUE_{name}';".encode() for name in (
                    'DEFAULT_PRODUCT_NAME', 'DEFAULT_REPLY_STYLE_GUIDE', 'NOTIFY_USER_GUIDANCE',
                    'PLAN_MODE_GUIDANCE', 'TODO_LIST_GUIDANCE', 'WINDOWS_NOTES',
                    'ADDITIONAL_DIRS_SECTION_PROSE', 'SKILLS_SECTION_PROSE',
                    'SKILLS_SECTION_INACTIVE_PROSE', 'PLUGIN_SECTIONS_PROSE',
                )
            )),
            p + 'organizationInstructions.ts': b'\n'.join((
                b'export const ORGANIZATION_INSTRUCTIONS_HINT =\n  "VALUE_HINT";',
                b"export const ORGANIZATION_INSTRUCTIONS_TAG = 'organizationInstructions';",
            )),
            p + 'coding.md': b'coding',
            p + 'delivering-work.md': b'${plan_mode_guidance}delivery',
            p + 'project-information.md': b'project.${agents_md_update}\n${agents_md}',
        }
        with patch.object(assembled_a, 'KIMI_EVIDENCE', {}):
            artifact, = assembled_a.extract('kimi-code', blobs.get, [])
            self.assertTrue(artifact['text'].startswith('VALUE_DEFAULT_PRODUCT_NAME VALUE_DEFAULT_REPLY_STYLE_GUIDEcoding\nA'))
            self.assertIn('{{#if plan_mode_available}}VALUE_PLAN_MODE_GUIDANCE', artifact['text'])
            self.assertIn('{{#if organization_instructions_present}}# Organization Instructions\n\nVALUE_HINT\n\n<organizationInstructions>\n${organization_instructions}\n</organizationInstructions>', artifact['text'])
            self.assertIn('project. If you change anything an `AGENTS.md` documents', artifact['text'])
            self.assertIn('{{#if skills_present}}', artifact['text'])
            self.assertIn('VALUE_SKILLS_SECTION_PROSE', artifact['text'])
            self.assertIn('${agents_md}', artifact['text'])
            self.assertEqual(artifact['source_path'], p + 'system.md')
            self.assertIn(p + 'coding.md', artifact['evidence_paths'])
            del blobs[p + 'coding.md']
            with self.assertRaisesRegex(ValueError, 'Missing upstream prompt assembly source'):
                assembled_a.extract('kimi-code', blobs.get, [])

    def test_zcode_optional_sections_stay_in_their_ordered_slots(self):
        base = assembled_a.ZCODE_CONTEXT
        blobs = {
            base + 'dynamic-sections.ts': b'if (tools.has("Skill") && hasSkills) { lines.push(" - Use Skill.",); }',
            base + 'sections/memory.ts': br'''function buildMemoryContent() {
  return [
    "# Memory",
    "",
    `Path: \`${memoryRoot}\``,
    ...(retrievalBranch === "default-index" ? [
      "After writing the file, update the index.",
    ] : []),
    "Done.",
  ].join("\n");
}''',
            assembled_a.ZCODE + 'memory/project-memory-retrieval-branch.ts':
                b'const PROJECT_MEMORY_SEMANTIC_RECALL_ENABLED = false;',
            base + 'total-tokens.ts': b'const TOTAL_TOKENS_BUDGET = 15_000_000; formatTotalTokensReminder(TOTAL_TOKENS_BUDGET)',
        }
        skill, memory, tokens = assembled_a.zcode_optional_sections(blobs.get)
        self.assertIn(' - Use Skill.', skill)
        self.assertIn('Path: `{{memoryRoot}}`', memory)
        self.assertIn('After writing the file', memory)
        self.assertIn('<total_tokens>15000000 tokens left</total_tokens>', tokens)

    def test_changed_assembly_evidence_fails_closed(self):
        for source in ('zcode', 'kimi-code'):
            with self.subTest(source=source), self.assertRaisesRegex(ValueError, 'evidence needs review'):
                assembled_a.extract(source, {}.get, [])
