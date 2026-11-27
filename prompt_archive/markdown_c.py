"""Extract prompt Markdown from MiniMax, Step Code and third-party indexes."""

from collections.abc import Callable
from hashlib import sha256
from pathlib import PurePosixPath
import re


# The relevant expressions use string literals and, for tool descriptions,
# occasional literal concatenation. Never evaluate expressions or call JS.
JS_STRING = r"""(?:"(?:\\[\s\S]|[^"\\\r\n])*"|'(?:\\[\s\S]|[^'\\\r\n])*'|`(?:\\[\s\S]|[^`\\])*`)"""
JS_LITERAL = re.compile(JS_STRING)
JS_EXPRESSION = rf"{JS_STRING}(?:\s*\+\s*{JS_STRING})*"
ESCAPE = re.compile(r"\\(\r?\n|u\{[0-9a-fA-F]+\}|u[0-9a-fA-F]{4}|x[0-9a-fA-F]{2}|[^\r\n])")
ESCAPES = {"n": "\n", "r": "\r", "t": "\t", "b": "\b", "f": "\f", "v": "\v", "0": "\0"}
MUSE_AGENT_INSTRUCTIONS = {
    "AGENTS.md", "HEARTBEAT.md", "IDENTITY.md", "PROACTIVE_PREFERENCES.md", "SOUL.md", "TOOLS.md",
}
PIEBALD_PREFIXES = {
    "system-prompt-": "system-prompts",
    "system-reminder-": "system-reminders",
    "agent-prompt-": "agent-prompts",
    "tool-description-": "tool-descriptions",
    "tool-parameter-": "tool-parameters",
    "skill-": "skills",
}


def _entry(category, path, text, description, label=""):
    key = f"{path}:{label}"
    name = re.sub(r"[^a-z0-9]+", "-", f"{PurePosixPath(path).stem}-{label}".lower()).strip("-")
    return {
        "category": category,
        "name": f"{name[:110]}-{sha256(key.encode()).hexdigest()[:12]}",
        "text": text,
        "source_path": path,
        "description": description,
    }


def _decode_js(expression):
    def decode_escape(match):
        token = match[1]
        if token in ("\n", "\r\n"):
            return ""
        if token.startswith(("u", "x")) and len(token) > 1:
            return chr(int(token[1:].strip("{}"), 16))
        return ESCAPES.get(token, token)

    return "".join(ESCAPE.sub(decode_escape, match[0][1:-1]) for match in JS_LITERAL.finditer(expression))


def _mini_markdown(path):
    parts = PurePosixPath(path).parts
    name = parts[-1]
    if "skills" in parts:
        return "skills" if name == "SKILL.md" else None
    if "assets/agents/" in path and name != "README.md":
        if name == "PTC_TOOL_CALLS.md.hbs":
            return "tool-guidance"
        if "modes" in parts:
            return "mode-prompts"
        return "system-prompts"
    if "/assets/prompts/" in path:
        return "system-prompts"
    return None


def _archive_category(path, piebald):
    parts = PurePosixPath(path).parts
    name = parts[-1]
    if not name.endswith(".md"):
        return None
    if piebald:
        if len(parts) != 2 or parts[0] != "system-prompts":
            return None
        return next((category for prefix, category in PIEBALD_PREFIXES.items() if name.startswith(prefix)), None)
    if name == "SKILL.md":
        return "skills"
    if name.lower().startswith(("readme", "license", "notice", "changelog")) or len(parts) < 2:
        return None
    if "skills" in parts and "references" in parts[parts.index("skills") + 1:-1]:
        return "supporting-instructions"
    if parts[:2] == ("Meta", "muse-agent"):
        if len(parts) == 3:
            if name == "system_prompt.md":
                return "system-prompts"
            return "supporting-instructions" if name in MUSE_AGENT_INSTRUCTIONS else None
        if len(parts) == 4 and parts[2] == "docs":
            return "supporting-instructions"
    if len(parts) == 3 and parts[:2] == ("Meta", "muse-code"):
        if re.fullmatch(r"muse-spark-[0-9.]+-muse-code\.md", name):
            return "system-prompts"
        return None
    if "agents" in parts:
        return "agent-prompts"
    if "tools" in parts or name.startswith(("tool-", "tool_")):
        return "tool-descriptions"
    if "prompts" in parts or "output-styles" in parts:
        return "system-prompts"
    if len(parts) == 2 or len(parts) == 3 and parts[1] in {"Codex", "claude-code"}:
        return "system-prompts"
    if len(parts) == 4 and parts[1:3] == ("Codex", "old"):
        return "system-prompts"
    return None


def _tool_descriptions(path, text):
    pattern = re.compile(rf"^\s*description\s*:\s*({JS_EXPRESSION})(?=\s*,)", re.M)
    for index, match in enumerate(pattern.finditer(text), 1):
        value = _decode_js(match[1])
        if value.strip():
            yield _entry("tools", path, value,
                         "Literal tool or parameter description. Template expressions depend on runtime values.",
                         str(index))


def _array_lines(text):
    pattern = rf"^[ \t]*({JS_STRING}),[ \t]*$"
    return [_decode_js(match[1]) for match in re.finditer(pattern, text, re.M)]


def _step_text(path, text):
    if path.endswith("/step/system-prompt.ts"):
        rules = re.search(r"^const TOOL_RULES:[^\n]*= \{\n([\s\S]*?)^\};", text, re.M)
        if rules:
            for rule in re.finditer(rf"^[ \t]*(\w+):\s*({JS_STRING}),", rules[1], re.M):
                yield _entry("tool-guidance", path, _decode_js(rule[2]),
                             "Step system appendix rule included when this tool is active.", rule[1])
        sections = re.finditer(
            r"^\tconst (\w+Section) = [^\n]*\n\t\t\? \[\n([\s\S]*?)^\t\t\t\]\n\t\t: \[\];",
            text, re.M,
        )
        for section in sections:
            if lines := _array_lines(section[2]):
                yield _entry("system-prompts", path, "\n".join(lines),
                             "Literal lines of an optional Step system appendix section.", section[1])
        fixed = re.search(r"^\tconst sections(?::[^\n=]+)? = \[\n([\s\S]*?)^\t\];", text, re.M)
        if fixed and (lines := _array_lines(fixed[1])):
            yield _entry("system-prompts", path, "\n\n".join(lines),
                         "Static entries of the Step appendix. Conditional sections and environment text are assembled separately.",
                         "appendix-fixed")
        for index, push in enumerate(re.finditer(rf"sections\.push\(\s*({JS_STRING}),?\s*\);", text), 1):
            yield _entry("system-prompts", path, _decode_js(push[1]),
                         "Literal line appended when the corresponding Step tool configuration is enabled.",
                         f"appendix-conditional-{index}")
    elif path.endswith("/core/system-prompt.ts"):
        base = re.search(r"let prompt = `(\$\{introduction\}[\s\S]*?)\n\n\$\{\n", text)
        if base:
            yield _entry("system-prompts", path, base[1],
                         "Common prompt template preceding optional runtime documentation and context.", "base")
        for index, match in enumerate(re.finditer(rf"addGuideline\(({JS_STRING})\)", text), 1):
            yield _entry("system-prompts", path, _decode_js(match[1]),
                         "Literal guideline selected by the common Step prompt builder.", f"guideline-{index}")
    elif path.endswith("/apps/cli/src/main.ts") or path == "apps/cli/src/main.ts":
        match = re.search(rf"\bintroduction:\s*({JS_EXPRESSION})(?=\s*,)", text)
        if match:
            yield _entry("system-prompts", path, _decode_js(match[1]),
                         "Product introduction passed into the common prompt builder.", "introduction")
    elif path.endswith("/features/plan-mode-prompt.ts"):
        for index, match in enumerate(re.finditer(rf"return\s+({JS_STRING});", text), 1):
            if "<collaboration_mode>" in match[1]:
                yield _entry("system-prompts", path, _decode_js(match[1]),
                             "Literal plan-mode runtime message with its runtime expressions.", f"collaboration-{index}")
    elif path.endswith(("/compaction/compaction.ts", "/compaction/branch-summarization.ts")):
        pattern = rf"^const ((?:\w*PROMPT|SUMMARY_FORMAT|SUMMARY_DETAIL_RULES))\s*=\s*({JS_STRING});"
        for match in re.finditer(pattern, text, re.M):
            yield _entry("system-prompts", path, _decode_js(match[2]),
                         "Literal fragment of the Step session summarization prompt.", match[1])
    elif path.endswith("/core/tools/tool-definition-wrapper.ts"):
        return
    elif "/core/tools/" in path or path.endswith(("/step/search-web-tool.ts", "/features/plan-mode-tools.ts")):
        yield from _tool_descriptions(path, text)
    elif path.endswith("/features/subagent/tool-description.ts"):
        if lines := _array_lines(text):
            yield _entry("tools", path, "\n".join(lines),
                         "Subagent tool description lines. The dynamic agent catalog is omitted.", "subagent")
    elif path.endswith("/features/step-subagent-agents.ts"):
        for entry in _tool_descriptions(path, text):
            entry["category"] = "agent-prompts"
            yield entry


def extract(source_id: str, read_blob: Callable[[str], bytes | None], paths: list[str]) -> list[dict]:
    """Extract committed text fragments. The caller provides the selected Git paths."""
    entries = []
    for path in sorted(set(paths)):
        if not path.endswith((".md", ".txt", ".hbs", ".ts")):
            continue
        blob = read_blob(path)
        if not blob:
            continue
        text = blob.decode("utf-8")
        category = None
        description = "Upstream prompt text or template. Runtime placeholders are preserved."
        if source_id == "minimax-code":
            if path.endswith(".ts"):
                if path.endswith("/goal/src/tool-defs.ts") or "/core/tools/" in path:
                    entries.extend(_tool_descriptions(path, text))
                continue
            category = _mini_markdown(path)
        elif source_id == "step-code":
            if path.endswith(".ts"):
                entries.extend(_step_text(path, text))
                continue
            if path.endswith("/SKILL.md"):
                category = "skills"
                description = "Usage instructions for an example skill shipped with Step Code."
            elif "/examples/extensions/subagent/prompts/" in path:
                category = "agent-prompts"
                description = "Subagent example prompt shipped with Step Code."
        elif source_id in {"system-prompts-leaks", "claude-code-system-prompts"}:
            category = _archive_category(path, source_id == "claude-code-system-prompts")
            description = "Third-party reference excerpt. Upstream redistribution rights and runtime assembly are unverified."
        if category and text.strip():
            entries.append(_entry(category, path, text, description))
    return entries
