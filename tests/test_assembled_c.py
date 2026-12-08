"""Exercise call-chain assembly against small in-memory source fixtures."""

import unittest

from prompt_archive import assembled_c as assembled


class AssembledCTests(unittest.TestCase):
    def extract(self, source, files):
        blobs = {name: text.encode() for name, text in files.items()}
        return assembled.extract(source, blobs.get, list(blobs))

    def minimax_sources(self):
        sources = {
            assembled.MINIMAX_CATALOG: (
                "canonical === PRIMARY_AGENT_NAME && usesV2Prompts(input)\n"
                "input.surface !== 'task-child'\n"
                "includeAllLayer: canonical !== PRIMARY_AGENT_NAME || parts.coreTemplate === undefined"
            ),
            assembled.MINIMAX_PROFILE: (
                "if (!definition.promptSnapshot) return definition;\n"
                "const snapshot = catalog.renderPromptSnapshot(input, definition.promptSnapshot);\n"
                "return { ...definition, promptSnapshot: snapshot, systemPrompt: snapshot.systemPrompt };"
            ),
            assembled.MINIMAX_BUILD: (
                "staticIdentity = profile\n"
                "corePrompt: identityCorePrompt(profile?.corePrompt ?? agent.systemPrompt, identity)\n"
                "instructionsPreamble: INSTRUCTIONS_CONTEXT_PREAMBLE\n"
                "runtimeRules: desktopRuntimeRules(process.platform)\n"
                "environment: scope.environment\nmemory: layers.memory\n"
                "composeSystemPromptSections(facts)\n"
                "coordinatorIdentity: isCoordinatorProfile(profile)"
            ),
            assembled.MINIMAX_RULES: '''export const INSTRUCTIONS_CONTEXT_PREAMBLE = "Read additional instructions.";
export const SYSTEM_REMINDER_DESCRIPTION = "The harness adds reminders.";
export const TOOL_CALL_PREAMBLE_REMINDER = "Give a preamble.";
export const LANGUAGE_RULES = "Match the user's language.";
export const ENVIRONMENT_RULES = "Use the working directory.";
export const FILE_OPERATION_RULES = "- Inspect files first.";
export const WINDOWS_HOST_RULES = "- Preserve line endings.";
''',
            assembled.MINIMAX_ENV_FACTS: '''export async function collectPromptEnvironment() {
  return {
    entries: [
      'Session environment details:',
      `- Primary working directory: ${workspaceDir}`,
    ],
    rules: [ENVIRONMENT_RULES],
  };
}
''',
            assembled.MINIMAX_COMPOSE: (
                "composeIdentityPrompt(facts, keep)\nenvironmentContextBlock(facts.environment)\n"
                "instructionsPreamble(facts, globalInstructions || projectInstructions)\n"
                "facts.skillsCatalog.trim()\nfacts.subagentCatalog?.trim()"
            ),
            assembled.MINIMAX_RUNTIME_RULES: (
                "{ heading: '# Harness', guidance: rules.harness, rule: true }\n"
                "heading: '## Response Style'\nheading: '## Preamble messages'\n"
                "function insertUnderHeading(prompt, headingIndex, guidanceLines) {}"
            ),
            assembled.MINIMAX_ENV_BLOCK: '''return ['# Environment', ...facts.entries, ...rules].join('\\n');
''',
            assembled.MINIMAX_PTC: "# Tool calls in this turn\n{{#if tools.read}}Use read.{{/if}}\n",
        }
        for mode in ("tui", "coding", "work"):
            sources[f"{assembled.MINIMAX_ASSETS}/{mode}/SYSTEM.md.hbs"] = (
                '{{#if (lookup (lookup @root "ptc") "enabled")}}\n'
                '{{{lookup (lookup @root "ptc") "section"}}}\n{{/if}}\n'
                f'# Harness\n{mode} identity.\n\n## Response Style\nKeep it clear.\n\n'
                '## Preamble messages\nBegin the work.\n'
            )
        return sources

    def test_minimax_inline_ptc_and_runtime_boundaries(self):
        results = self.extract("minimax-code", self.minimax_sources())

        self.assertEqual([item["name"] for item in results], [
            "minimax-v2-tui-interactive", "minimax-v2-coding-interactive",
            "minimax-v2-work-interactive",
        ])
        for item in results:
            text = item["text"]
            self.assertIn('{{#if (lookup (lookup @root "ptc") "enabled")}}\n# Tool calls in this turn', text)
            self.assertNotIn('lookup (lookup @root "ptc") "section"', text)
            self.assertIn("## Response Style\nMatch the user's language.", text)
            self.assertIn("{{#if windows}}\n- Preserve line endings.", text)
            self.assertIn("- Primary working directory: {{primary-working-directory}}", text)
            positions = [text.index(fragment) for fragment in (
                "Read additional instructions.", "# Environment", "{{memory-blocks}}", "{{skill-catalog}}",
            )]
            self.assertEqual(positions, sorted(positions))

    def test_minimax_rejects_changed_path_evidence(self):
        files = self.minimax_sources()
        files[assembled.MINIMAX_BUILD] = "new behavior"

        with self.assertRaisesRegex(ValueError, "Unreviewed MiniMax composition evidence"):
            self.extract("minimax-code", files)

    def test_step_assembles_base_optional_context_and_tool_rules(self):
        files = {
            assembled.STEP_CLI: '''systemPromptProduct: {
  introduction: "You are StepCode.",
  includeDocumentation: false,
  promptAppendix: buildStepSystemPromptAppendix,
}''',
            assembled.STEP_CORE: r'''function buildSystemPrompt() {
	addGuideline("Use either shell");
	addGuideline("Use PowerShell");
	addGuideline("Use bash");
	addGuideline("Be concise");
	addGuideline("Show paths");
	let prompt = `${introduction}

Available tools:
${toolsList}

Guidelines:
${guidelines}

${
	ignored
}`;
	// Append project context files
	if (contextFiles.length > 0) {
		prompt += "\n\n<project_context>\n\n";
		prompt += "Project instructions:\n\n";
		prompt += `<project_instructions path="${filePath}">\n${content}\n</project_instructions>\n`;
		prompt += "</project_context>\n";
	}

	// Append skills section
}''',
            assembled.STEP_APPENDIX: '''const TOOL_RULES: ToolRules = {
	read_file: "Read the given file.",
};
function buildEnvironment() {
	const lines = [
		"<env>",
		`Working directory: ${cwd}`,
		"</env>",
	];
}
function buildAppendix() {
	const planModeSection = active.has("exit_plan_mode")
		? [
				"# Plan mode",
				"The user controls this mode.",
			]
		: [];
	const sections = [
		"# StepCode operating contract",
		buildEnvironmentSection(context, operatingMode),
		...planModeSection,
	];
	sections.push("Then run.");
	sections.push("Write when allowed.");
	sections.push("No inspection tools.");
	sections.push("Read-only tools.");
}''',
        }
        result, = self.extract("step-code", files)

        self.assertTrue(result["text"].startswith("You are StepCode."))
        self.assertIn("{{#if exit-plan-mode-tool-active}}\n# Plan mode", result["text"])
        self.assertIn("{{#if tool-read_file}}\n- read_file: Read the given file.", result["text"])
        self.assertIn("Working directory: {{working-directory}}", result["text"])
        order = [result["text"].index(s) for s in (
            "{{append-system-prompt}}", "<project_context>", "{{skill-instructions}}",
            "# StepCode operating contract", "# Plan mode", "Tool selection:",
        )]
        self.assertEqual(order, sorted(order))
        self.assertTrue(result["text"].endswith("Current working directory: {{working-directory}}"))

    def test_independent_third_party_fragments_do_not_imply_assembly(self):
        files = {"system-prompts/system-prompt-example.md": "Read the workspace."}
        self.assertEqual(self.extract("claude-code-system-prompts", files), [])


if __name__ == "__main__":
    unittest.main()
