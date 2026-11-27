import unittest
from prompt_archive import group_tools


class GroupToolTests(unittest.TestCase):
    def test_mimo_imported_descriptions_and_parameter_text_are_one_tool(self):
        directory = 'packages/cli/src/tool/'
        code = (b'import BASE from "./bash.txt";\n'
                b'import GPT from "./bash.gpt.txt";\n')
        records = [
            {'category': 'tools', 'name': 'bash', 'source_path': directory+'bash.txt', 'text': 'BASE', 'description': 'tool'},
            {'category': 'tools', 'name': 'bash-gpt', 'source_path': directory+'bash.gpt.txt', 'text': 'GPT', 'description': 'tool'},
            {'category': 'tools', 'name': 'bash-source', 'source_path': directory+'bash.ts', 'text': 'ARGUMENT', 'description': '静态提取的工具或参数描述字符串'},
        ]
        output = group_tools.group(records, 'mimo-code', lambda p: code if p == directory+'bash.ts' else b'')
        [tool] = output
        self.assertEqual(tool['name'], 'bash')
        self.assertIn('BASE', tool['text'])
        self.assertIn('GPT', tool['text'])
        self.assertIn('ARGUMENT', tool['text'])
        self.assertEqual(tool['evidence_paths'], [directory+'bash.txt', directory+'bash.gpt.txt'])

    def test_step_descriptions_for_one_named_tool_are_merged(self):
        path = 'packages/coding-agent/src/core/tools/edit.ts'
        items = [{'category':'tools','name':name,'source_path':path,'text':text,'description':'literal'}
                 for name,text in [('one','Tool body'),('two','Parameter')]]
        [result] = group_tools.group(items, 'step-code', lambda _: b'const tool = { name: "edit" };')
        self.assertEqual(result['name'], 'edit')
        self.assertIn('Tool body', result['text'])
        self.assertIn('Parameter', result['text'])

    def test_unrelated_tools_in_shared_file_are_not_merged(self):
        path = 'multi.ts'
        items = [{'category':'tools','name':name,'source_path':path,'text':name,'description':'literal'}
                 for name in ('first','second')]
        self.assertEqual(group_tools.group(items, 'other', lambda _: b''), items)

    def test_minimax_goal_tools_split_one_file_into_named_tools(self):
        source = '''\nexport const AToolDef = {\n  name: 'create_goal',\n  description: 'Create goal',\n} as const satisfies ToolDefinition;
export const BToolDef = {\n  name: 'update_goal',\n  description: 'Update goal',\n} as const satisfies ToolDefinition;
export const CToolDef = {\n  name: 'get_goal',\n  description: 'Get goal',\n} as const satisfies ToolDefinition;\n'''
        result = group_tools.goal_tools(lambda _: source.encode())
        self.assertEqual([x['name'] for x in result], ['create_goal','update_goal','get_goal'])
        self.assertIn('Update goal', result[1]['text'])
        self.assertNotIn('Create goal', result[1]['text'])

    def test_minimax_unknown_definition_breaks_loudly(self):
        with self.assertRaisesRegex(ValueError, 'tool definitions changed'):
            group_tools.goal_tools(lambda _: b"export const AToolDef = { name: 'other' }")

if __name__ == '__main__':
    unittest.main()
