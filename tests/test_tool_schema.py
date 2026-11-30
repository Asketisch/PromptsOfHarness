"""Tests for unified cross-harness Tool IR extraction and normalized Markdown rendering."""

import unittest

from prompt_archive.tool_schema import extract_tools


class ToolSchemaTests(unittest.TestCase):
    def test_codex_rust_tool_extracts_input_params_and_output_schema(self):
        path = 'codex-rs/core/src/tools/handlers/sample_spec.rs'
        src = b'''
fn sample_output_schema() -> Value {
    json!({ "type": "object", "properties": { "tokens": { "type": "integer" } } })
}

pub(crate) fn create_sample_tool() -> ToolSpec {
    let properties = BTreeMap::from([
        ("file_path".to_string(), JsonSchema::string(Some("Path to inspect.".to_string()))),
        ("recursive".to_string(), JsonSchema::boolean(Some("Recurse into subdirectories.".to_string()))),
    ]);
    ToolSpec::Function(ResponsesApiTool {
        name: "sample_tool".to_string(),
        description: "Inspect a workspace path.".to_string(),
        strict: true,
        defer_loading: None,
        parameters: JsonSchema::object(properties, Some(vec!["file_path".to_string()]), None),
        output_schema: Some(sample_output_schema().into()),
    })
}

#[cfg(test)]
mod tests {
    fn test_ignore() {
        let t = ResponsesApiTool { name: "ignored_test_tool".to_string(), description: "No".to_string(), strict: false, defer_loading: None, parameters: JsonSchema::object(Default::default(), None, None), output_schema: None };
    }
}
'''
        recs = extract_tools('codex', {path: src}.get, [path])
        self.assertEqual([r['tool'] for r in recs], ['sample_tool'])
        text = recs[0]['text']
        self.assertIn('schema_origin: rust-json-schema', text)
        self.assertIn('output_contract: structured-output-schema', text)
        self.assertIn('| `file_path` | `string` | Yes | `-` | Path to inspect. |', text)
        self.assertIn('| `recursive` | `boolean` | No | `-` | Recurse into subdirectories. |', text)
        self.assertIn('sample_output_schema', text)

    def test_zcode_zod_contract_pairs_input_and_output_schema(self):
        handler = 'apps/zcode-cli/packages/core/src/tool/handlers/read.ts'
        contract = 'apps/zcode-cli/packages/contracts/src/tools/read.ts'
        blobs = {
            contract: b'''
export const READ_DEFAULT_MAX_LINES = 2_000;
const ReadProviderInputBaseSchema = z.object({
  file_path: z.string().describe("Absolute path"),
  limit: z.number().int().optional().describe("Line limit"),
});
export const ReadOutputSchema = z.object({ type: z.string() });
''',
            handler: b'''
const READ_PROVIDER_DESCRIPTION = "Read up to ${READ_DEFAULT_MAX_LINES} lines.";
function formatReadOutput(out) { return out; }
''',
        }
        [rec] = extract_tools('zcode', blobs.get, list(blobs))
        self.assertEqual(rec['rel_path'], 'read.md')
        self.assertIn('Read up to 2000 lines.', rec['text'])
        self.assertIn('| `file_path` | `string` | Yes |', rec['text'])
        self.assertIn('| `limit` | `integer` | No |', rec['text'])
        self.assertIn('ReadOutputSchema', rec['text'])
        self.assertIn('formatReadOutput', rec['text'])

    def test_gemini_merges_model_snapshots_into_single_tool_with_llm_content(self):
        snap = 'packages/core/src/tools/definitions/__snapshots__/coreToolsModelSnapshots.test.ts.snap'
        impl = 'packages/core/src/tools/activate-skill.ts'
        snap_body = '''// Vitest Snapshot v1
exports[`coreTools snapshots for specific models > Model: gemini-2.5-pro > snapshot for tool: activate_skill 1`] = `
{
  "description": "Activate skill v25.",
  "name": "activate_skill",
  "parametersJsonSchema": {
    "properties": { "name": { "type": "string", "description": "Skill name" } },
    "required": ["name"],
    "type": "object"
  },
}
`;

exports[`coreTools snapshots for specific models > Model: gemini-3-pro-preview > snapshot for tool: activate_skill_single 1`] = `
{
  "description": "Activate single skill v3.",
  "name": "activate_skill",
  "parametersJsonSchema": {
    "properties": { "name": { "type": "string", "description": "Skill name" } },
    "required": ["name"],
    "type": "object"
  },
}
`;
'''.encode()
        blobs = {
            snap: snap_body,
            impl: b'const name = "activate_skill"; return { llmContent: "ok", returnDisplay: "ok" };',
        }
        [rec] = extract_tools('gemini-cli', blobs.get, list(blobs))
        self.assertEqual(rec['rel_path'], 'activate_skill.md')
        self.assertIn('gemini-2.5-pro', rec['text'])
        self.assertIn('gemini-3-pro-preview', rec['text'])
        self.assertIn('Activate skill v25.', rec['text'])
        self.assertIn('Activate single skill v3.', rec['text'])
        self.assertIn('`llmContent`**', rec['text'])
        self.assertIn('`returnDisplay`**', rec['text'])

    def test_deepseek_dsl_folds_prompt_section_and_eliminates_replay_duplicates(self):
        tool_ts = 'packages/fs/tool-fs/src/read.ts'
        snap = 'snapshots/session/text-turn/tool-schemas.expected.json'
        blobs = {
            tool_ts: b'''
ctx.systemPrompt.section({ name: 'tool:read', order: 10, text: 'Prefer read over cat.' })
ctx.tools.register(defineTool({
  name: 'read',
  description: 'Read a file.',
  parameters: {
    file_path: { type: 'string', required: true, description: 'Target file' },
  },
  output: {
    schema: { type: 'object' },
  },
}))
''',
            snap: b'{"initial": [{"name": "read", "description": "Replay read.", "parameters": {"properties": {"file_path": {"type": "string"}}, "required": ["file_path"]}}]}',
        }
        [rec] = extract_tools('deepseek-harness', blobs.get, list(blobs))
        self.assertEqual(rec['rel_path'], 'read.md')
        self.assertIn('Prefer read over cat.', rec['text'])
        self.assertIn('Replay read.', rec['text'])
        self.assertIn('structured-and-rendered', rec['text'])

    def test_step_typebox_folds_tool_rules_and_qwen_resolves_tool_names(self):
        step_read = 'packages/coding-agent/src/core/tools/read.ts'
        step_app = 'packages/coding-agent/src/step/system-prompt.ts'
        step_blobs = {
            step_read: b'''
const readSchema = Type.Object({
  path: Type.String({ description: "File path" }),
  limit: Type.Optional(Type.Number({ description: "Max lines" })),
});
export interface ReadToolDetails { truncated?: boolean; }
export const readTool = { name: "read", description: "Read text file." };
''',
            step_app: b'''const TOOL_RULES = {\n\tread: "Use read instead of cat.",\n};\n''',
        }
        [step_rec] = extract_tools('step-code', step_blobs.get, list(step_blobs))
        self.assertEqual(step_rec['rel_path'], 'read.md')
        self.assertIn('| `path` | `string` | Yes |', step_rec['text'])
        self.assertIn('| `limit` | `number` | No |', step_rec['text'])
        self.assertIn('TOOL_RULES[read]', step_rec['text'])
        self.assertIn('ReadToolDetails', step_rec['text'])

        qwen_names = 'packages/core/src/tools/tool-names.ts'
        qwen_tool = 'packages/core/src/tools/read-file.ts'
        qwen_blobs = {
            qwen_names: b"export const ToolNames = { READ_FILE: 'read_file' };\nexport const ToolDisplayNames = { READ_FILE: 'ReadFile' };\n",
            qwen_tool: b'''
export class ReadFileTool {
  static readonly Name = ToolNames.READ_FILE;
  constructor() {
    super(
      ReadFileTool.Name,
      ToolDisplayNames.READ_FILE,
      buildDesc({}),
      Kind.Read,
      { properties: { file_path: { type: 'string', description: 'Abs path' } }, required: ['file_path'] },
    );
  }
}
''',
        }
        [qwen_rec] = extract_tools('qwen-code', qwen_blobs.get, list(qwen_blobs))
        self.assertEqual(qwen_rec['tool'], 'read_file')
        self.assertIn('| `file_path` | `string` | Yes |', qwen_rec['text'])
