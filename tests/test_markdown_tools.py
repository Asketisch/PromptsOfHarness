import unittest
from prompt_archive.markdown_tools import extract, extract_literals


class ToolDescriptionsTests(unittest.TestCase):
    def test_extracts_literal_descriptions_and_parameter_guidance(self):
        source = '''// description: "not a tool"
const TEXT = "description: 'not a field'";
const FOO_DESCRIPTION = "Tool\\noperation";
const todoToolDescription = `Long tool prompt`;
const tool = { description: 'Read files safely', parameters: z.string().describe(`Path to file`) };
'''
        self.assertEqual(extract_literals(source), [
            ('工具描述', 'Tool\noperation'), ('工具描述', 'Long tool prompt'), ('描述', 'Read files safely'), ('参数描述', 'Path to file'),
        ])
        [record] = extract(lambda _: source.encode(), ['src/tools/read.ts'])
        self.assertIn('Read files safely', record['text'])
        self.assertNotIn('const tool', record['text'])
        self.assertEqual(record['source_path'], 'src/tools/read.ts')

    def test_skips_dynamic_or_concatenated_descriptions(self):
        source = '''const x = { description: `Read ${dynamic}`,
 description: "a" + suffix, description: importedDescription,
 description: "static" }'''
        self.assertEqual(extract_literals(source), [('描述', 'static')])

    def test_unknown_escapes_are_not_misrepresented(self):
        source = r'''const x = { description: "bad\q", other: "hello" };'''
        self.assertEqual(extract_literals(source), [])
