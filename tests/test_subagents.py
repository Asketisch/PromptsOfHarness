"""Tests for built-in subagent prompt and tool-config extraction."""

import unittest

from prompt_archive.subagents import extract_subagents


class SubagentsTests(unittest.TestCase):
    def test_claude_code_agents_split_into_prompt_and_tool_config_pairs(self):
        path = 'Anthropic/claude-code/agents/Explore.md'
        src = b'''---
name: Explore
whenToUse: Fast read-only search agent.
disallowedTools: Agent, Edit, Write
model: inherit
omitClaudeMd: true
---

You are a file search specialist.
'''
        recs = extract_subagents('system-prompts-leaks', {path: src}.get, [path])
        by_rel = {r['rel_path']: r for r in recs}
        self.assertEqual(set(by_rel), {'explore/prompt.md', 'explore/tool-config.md'})
        self.assertEqual(by_rel['explore/prompt.md']['target_vendor'], 'Anthropic')
        self.assertEqual(by_rel['explore/prompt.md']['target_harness'], 'claude-code')
        self.assertIn('Fast read-only search agent.', by_rel['explore/prompt.md']['text'])
        self.assertIn('You are a file search specialist.', by_rel['explore/prompt.md']['text'])
        cfg = by_rel['explore/tool-config.md']['text']
        self.assertIn('disallowed_tools:', cfg)
        self.assertIn('  - Edit', cfg)
        self.assertIn('omitClaudeMd: true', cfg)

    def test_codex_extracts_empty_explorer_toml_and_commented_awaiter(self):
        role = 'codex-rs/core/src/agent/role.rs'
        exp_toml = 'codex-rs/core/assets/agent/builtins/explorer.toml'
        aw_toml = 'codex-rs/core/assets/agent/builtins/awaiter.toml'
        blobs = {
            role: b'''mod built_in {
    fn configs() {
        BTreeMap::from([
            (
                "explorer".to_string(),
                AgentRoleConfig {
                    description: Some(r#"Use explorer for questions."#.to_string()),
                    config_file: Some("explorer.toml".to_string().parse().unwrap_or_default()),
                }
            ),
//            (
//                "awaiter".to_string(),
//                AgentRoleConfig {
//                    description: Some(r#"Use awaiter for long commands."#.to_string()),
//                    config_file: Some("awaiter.toml".to_string().parse().unwrap_or_default()),
//                }
//            ),
        ])
    }
}''',
            exp_toml: b'',
            aw_toml: b'model_reasoning_effort = "low"\ndeveloper_instructions = "Wait patiently."\n',
        }
        recs = extract_subagents('codex', blobs.get, list(blobs))
        by_rel = {r['rel_path']: r for r in recs}
        self.assertIn('explorer/prompt.md', by_rel)
        self.assertIn('empty_builtin_toml: true', by_rel['explorer/tool-config.md']['text'])
        self.assertIn('Wait patiently.', by_rel['awaiter/prompt.md']['text'])
        self.assertIn('model_reasoning_effort: low', by_rel['awaiter/tool-config.md']['text'])

    def test_zcode_and_step_code_built_in_subagents(self):
        z_root = 'apps/zcode-cli/packages/core/src/subagent/'
        z_blobs = {
            z_root + 'profile.ts': b'createBuiltInExploreAgentProfile() { description:\n  "Search agent" }\ncreateBuiltInGeneralPurposeAgentProfile() { description:\n  "GP agent" }',
            z_root + 'explore.ts': b'export function buildExploreAgentPrompt(o) { return [\n  "Explore strictly.",\n  ].join("\\n"); }',
            z_root + 'explore-tools.ts': b'const EXPLORE_AGENT_ALLOWED_TOOLS = ["Bash", "Glob", "Read"] as const;\nconst EXPLORE_AGENT_EMBEDDED_SEARCH_ALLOWED_TOOLS = ["Bash", "Read"] as const;',
            z_root + 'general-purpose.ts': b'export function buildGeneralPurposeSystemPrompt() { return [\n  "Finish completely.",\n  ].join("\\n"); }',
            z_root + 'system-prompt.ts': b'const SUBAGENT_LAUNCHER_MESSAGES_NOTE = "Note.";\nexport function buildSubagentCommonNotes() { return [\n  "Notes:",\n  ].join("\\n"); }',
        }
        z_recs = {r['rel_path']: r for r in extract_subagents('zcode', z_blobs.get, list(z_blobs))}
        self.assertIn('explore/tool-config.md', z_recs)
        self.assertIn('Glob', z_recs['explore/tool-config.md']['text'])
        self.assertIn('general-purpose/prompt.md', z_recs)

        s_path = 'packages/coding-agent/src/features/step-subagent-agents.ts'
        s_blobs = {
            s_path: b'''const BUILTIN_AGENTS: readonly StepAgentConfig[] = [
  {
    name: "explore",
    description: "Read-only exploration",
    tools: ["read_file", "find_files"],
    systemPrompt: "Do not modify files.",
  },
];'''
        }
        s_recs = {r['rel_path']: r for r in extract_subagents('step-code', s_blobs.get, list(s_blobs))}
        self.assertEqual(set(s_recs), {'explore/prompt.md', 'explore/tool-config.md'})
        self.assertIn('read_file', s_recs['explore/tool-config.md']['text'])
        self.assertIn('Do not modify files.', s_recs['explore/prompt.md']['text'])

    def test_gemini_and_minimax_subagents_capture_schemas_and_frontmatter(self):
        g_blobs = {
            'packages/core/src/tools/definitions/base-declarations.ts': b"export const READ_FILE_TOOL_NAME = 'read_file';\n",
            'packages/core/src/agents/codebase-investigator.ts': b'''
const CodebaseInvestigationReportSchema = z.object({ Summary: z.string() });
export const CodebaseInvestigatorAgent = () => ({
  name: 'codebase_investigator',
  description: 'Deep analyzer.',
  inputConfig: {
    inputSchema: { type: 'object', properties: { objective: { type: 'string' } }, required: ['objective'] },
  },
  toolConfig: { tools: [READ_FILE_TOOL_NAME] },
  runConfig: { maxTimeMinutes: 10, maxTurns: 50 },
  promptConfig: { query: 'Inspect ${objective}', systemPrompt: 'Analyze thoroughly.' },
});
''',
        }
        g_recs = {r['rel_path']: r for r in extract_subagents('gemini-cli', g_blobs.get, list(g_blobs))}
        self.assertIn('codebase_investigator/tool-config.md', g_recs)
        self.assertIn('CodebaseInvestigationReportSchema', g_recs['codebase_investigator/tool-config.md']['text'])
        self.assertIn('read_file', g_recs['codebase_investigator/tool-config.md']['text'])

        m_blobs = {
            'packages/local-runtime-v2/assets/agents/builtin-agents.json': b'["explore"]',
            'packages/local-runtime-v2/assets/agents/explore/agent.md': b'---\ntools:\n  - bash\n  - read\n---\n',
            'packages/local-runtime-v2/assets/agents/explore/system-prompt.md.hbs': b'## Role: Explore\nRead only.',
        }
        m_recs = {r['rel_path']: r for r in extract_subagents('minimax-code', m_blobs.get, list(m_blobs))}
        self.assertIn('## Role: Explore', m_recs['explore/prompt.md']['text'])
        self.assertIn('  - bash', m_recs['explore/tool-config.md']['text'])
