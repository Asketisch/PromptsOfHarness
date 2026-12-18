"""Extract bundled runtime skills with native folder trees, scripts, and references."""
from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import PurePosixPath
import re


Reader = Callable[[str], bytes | None]

TEXT_SCRIPT_SUFFIXES = {'.py', '.sh', '.ps1', '.js', '.cjs', '.mjs', '.cs', '.csproj', '.slnx', '.swift'}
TEXT_DOC_SUFFIXES = {'.md', '.mdx', '.txt', '.d.ts'}
TEXT_ASSET_SUFFIXES = {'.yaml', '.yml', '.json', '.html', '.css', '.xml', '.xsd', '.dot', '.tex', '.csv', '.svg'}
BINARY_ASSET_SUFFIXES = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.woff2'}
EXTENSIONLESS_SCRIPTS = {'resolve-latest-model-info'}
EXTENSIONLESS_SKILL_DOCS = {'LICENSE', 'NOTICE'}
SKIP_BASENAMES = {'.gitignore', '.ds_store'}
SKIP_MD_STEMS = {'changelog', 'credits', 'third_party_notices'}
TEST_FILE_RE = re.compile(r'\.(?:test|spec)\.[A-Za-z0-9]+$', re.I)


@dataclass(frozen=True)
class SkillRootSpec:
    prefix: str
    dest_prefix: str = ''
    target: tuple[str, str] | None = None
    wrap_standalone_md: bool = False


# Data-driven mapping from committed repository skill trees to archive `skills/<rel>` paths.
SKILL_ROOTS: dict[str, tuple[SkillRootSpec, ...]] = {
    'codex': (
        SkillRootSpec('codex-rs/skills/src/assets/samples/'),
    ),
    'zcode': (
        SkillRootSpec('apps/zcode-cli/packages/bundled-skills/skills/'),
        SkillRootSpec('apps/zcode-cli/packages/skill-creator-plugin/skills/'),
        SkillRootSpec('apps/zcode-cli/packages/zcode-guide-plugin/skills/'),
        SkillRootSpec('apps/zcode-cli/packages/superpowers-plugin/skills/'),
    ),
    'gemini-cli': (
        SkillRootSpec('packages/core/src/skills/builtin/'),
    ),
    'kimi-code': (
        SkillRootSpec('packages/agent-core-v2/src/features/skill/catalog/builtin/'),
        SkillRootSpec('skills/use-kimi-code/', dest_prefix='use-kimi-code/'),
    ),
    'qwen-code': (
        SkillRootSpec('packages/core/src/skills/bundled/'),
    ),
    'deepseek-harness': (
        SkillRootSpec('packages/preset/agent-preset/skills/'),
        SkillRootSpec('packages/skill/skill-office/assets/office/', dest_prefix='office/'),
        SkillRootSpec(
            'packages/sandbox/sandbox-windows-acl/assets/diagnose-windows-sandbox-acl/',
            dest_prefix='diagnose-windows-sandbox-acl/',
        ),
    ),
    'mimo-code': (
        SkillRootSpec('packages/cli/src/skill/builtin/.bundle/'),
    ),
    'minimax-code': (
        SkillRootSpec('packages/local-runtime-v2/assets/agents/mavis/skills/'),
        SkillRootSpec('packages/local-runtime/assets/skills/lark-tools/cli-skills/'),
        SkillRootSpec('packages/local-runtime/assets/skills/'),
    ),
    'step-code': (
        SkillRootSpec(
            'packages/coding-agent/examples/extensions/dynamic-resources/',
            dest_prefix='dynamic-resources/',
        ),
    ),
    'mistral-vibe': (
        SkillRootSpec('vibe/plugins/builtins/vibe/skills/', dest_prefix='builtin-vibe/'),
        SkillRootSpec('vibe/plugins/cli/vibe-cli/skills/', dest_prefix='builtin-vibe-cli/'),
        SkillRootSpec('vibe/plugins/cli/herdr/skills/', dest_prefix='builtin-herdr/'),
        SkillRootSpec('.vibe/skills/', dest_prefix='repo-vibe/'),
        SkillRootSpec('.agents/skills/', dest_prefix='repo-agents/'),
    ),
    'system-prompts-leaks': (
        SkillRootSpec('Anthropic/claude-code/skills/', target=('Anthropic', 'claude-code')),
        SkillRootSpec('Anthropic/claude-design/skills/', target=('Anthropic', 'claude-design')),
        SkillRootSpec('Anthropic/artifact-types/', dest_prefix='artifact-types/', target=('Anthropic', 'claude')),
        SkillRootSpec('Google/antigravity/skills/', target=('Google', 'antigravity')),
        SkillRootSpec('GLM/skills/', target=('Z.ai', 'glm-leaks')),
        SkillRootSpec('Meta/muse-agent/skills/', target=('Meta', 'muse-agent')),
        SkillRootSpec('Meta/muse-code/skills/', target=('Meta', 'muse-code')),
        SkillRootSpec('OpenAI/Codex/skills/', target=('OpenAI', 'codex-leaks')),
        SkillRootSpec('OpenAI/dots/skills/', target=('OpenAI', 'dots')),
        SkillRootSpec('xAI/grok-bot/skills/', target=('xAI', 'grok-bot')),
    ),
}

DYNAMIC_SKILL_PATTERNS: dict[str, tuple[tuple[re.Pattern[str], SkillRootSpec], ...]] = {
    'deepseek-harness': (
        (re.compile(r'^packages/connector/[^/]+/skills/'), SkillRootSpec('')),
    ),
    'system-prompts-leaks': (
        (
            re.compile(r'^OpenAI/Codex/plugins/[^/]+/skills/'),
            SkillRootSpec('', target=('OpenAI', 'codex-leaks')),
        ),
        (
            re.compile(r'^OpenAI/Codex/plugins/[^/]+/shared/'),
            SkillRootSpec('', dest_prefix='shared/', target=('OpenAI', 'codex-leaks')),
        ),
    ),
}


def _match_skill_root(source_id: str, path: str) -> tuple[SkillRootSpec, str] | None:
    if '/test/fixtures/' in path or '/__tests__/' in path or '/node_modules/' in path:
        return None
    if source_id == 'zcode' and '/examples/CLAUDE_MD_TESTING.md' in path:
        return None

    for spec in SKILL_ROOTS.get(source_id, ()):
        if path.startswith(spec.prefix):
            return spec, path[len(spec.prefix):]
    for pattern, base_spec in DYNAMIC_SKILL_PATTERNS.get(source_id, ()):
        match = pattern.match(path)
        if match:
            dest_prefix = base_spec.dest_prefix
            if source_id == 'system-prompts-leaks' and dest_prefix == 'shared/':
                plugin = path.split('/')[3]
                dest_prefix = f'{plugin}/shared/'
            return SkillRootSpec(match.group(0), dest_prefix=dest_prefix, target=base_spec.target), path[match.end():]
    return None


def _classify_skill_file(rel: str) -> tuple[str, bool] | None:
    """Return (asset_kind, is_binary) if rel is an allowed skill file, else None."""
    p = PurePosixPath(rel)
    name = p.name
    lower_name = name.lower()
    if lower_name in SKIP_BASENAMES or TEST_FILE_RE.search(name):
        return None
    parts_lower = [part.lower() for part in p.parts[:-1]]

    # Check multi-part .d.ts before generic suffix checks.
    if lower_name.endswith('.d.ts'):
        return 'skill-reference', False

    suffix = p.suffix.lower()
    if not suffix:
        if 'scripts' in parts_lower or name in EXTENSIONLESS_SCRIPTS:
            return 'skill-script', False
        if name in EXTENSIONLESS_SKILL_DOCS or lower_name.startswith(('license', 'notice')):
            return ('skill-entry' if name in {'facebook', 'meta-threads', 'podcast', 'voice-calls'} else 'skill-reference'), False
        return None

    if suffix in ('.ts', '.tsx'):
        allowed_ts_context = (
            any(seg in parts_lower for seg in ('scripts', 'references', 'examples', 'assets'))
            or lower_name.endswith('-example.ts')
        )
        if not allowed_ts_context:
            return None
        return ('skill-script' if 'scripts' in parts_lower else 'skill-reference'), False

    if suffix in BINARY_ASSET_SUFFIXES:
        return 'skill-asset', True

    if suffix in TEXT_SCRIPT_SUFFIXES:
        return 'skill-script', False

    if suffix in TEXT_ASSET_SUFFIXES:
        return ('skill-asset' if suffix != '.json' or 'scripts' not in parts_lower else 'skill-script'), False

    if suffix in TEXT_DOC_SUFFIXES:
        if suffix == '.md' and p.stem.lower() in SKIP_MD_STEMS:
            return None
        if name == 'SKILL.md' or (len(p.parts) == 1 and suffix == '.md'):
            return 'skill-entry', False
        if 'references' in parts_lower or 'reference' in parts_lower or 'docs' in parts_lower or 'shared' in parts_lower:
            return 'skill-reference', False
        if 'scripts' in parts_lower:
            return 'skill-script', False
        if 'assets' in parts_lower or 'templates' in parts_lower:
            return 'skill-asset', False
        return 'skill-reference', False

    return None


def _normalize_dest_rel(source_id: str, spec: SkillRootSpec, rel: str) -> str | None:
    combined = spec.dest_prefix + rel
    # Strip hidden dot-segment only if accidentally present inside rel (MiMo handles .bundle via prefix).
    parts = PurePosixPath(combined).parts
    if not parts or any(part in ('', '.', '..') or part.startswith('.') for part in parts):
        return None
    if not all(re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9._-]*', part) for part in parts):
        return None
    return '/'.join(parts)


def extract_skills(
    source_id: str,
    read_blob: Reader,
    paths: list[str],
    *,
    allow_empty_paths: set[str] | None = None,
) -> list[dict]:
    """Migrate bundled skill directories preserving SKILL.md, scripts/, references/, and assets/."""
    allowed_empty = allow_empty_paths or set()
    records: list[dict] = []
    seen_targets: set[tuple[str | None, str | None, str]] = set()

    for path in sorted(set(paths)):
        matched = _match_skill_root(source_id, path)
        if not matched:
            continue
        spec, rel = matched
        classified = _classify_skill_file(rel)
        if classified is None:
            continue
        asset_kind, is_binary = classified
        dest_rel = _normalize_dest_rel(source_id, spec, rel)
        if not dest_rel:
            continue

        # MiniMax overlaps mavis/skills and local-runtime/assets/skills; keep first or skip duplicates safely.
        target_vendor, target_harness = spec.target if spec.target else (None, None)
        dedup_key = (target_vendor, target_harness, dest_rel)
        if dedup_key in seen_targets:
            continue

        blob = read_blob(path)
        if blob is None:
            continue
        is_empty_ok = (path in allowed_empty) or (PurePosixPath(path).name == '__init__.py')
        if not blob and not is_empty_ok:
            continue

        desc_map = {
            'skill-entry': '内置 Skill 主入口说明书，保留原始技能目录结构。',
            'skill-script': '随 Skill 分发的配套可执行/辅助脚本（静态归档，不执行）。',
            'skill-reference': 'Skill 配套参考文档、类型定义或示例。',
            'skill-asset': 'Skill 配套模板、配置或静态资源。',
        }
        record: dict = {
            'category': 'skills',
            'name': PurePosixPath(dest_rel).stem,
            'rel_path': dest_rel,
            'source_path': path,
            'description': desc_map[asset_kind],
            'asset_kind': asset_kind,
        }
        if spec.target:
            record['target_vendor'], record['target_harness'] = spec.target
        if is_empty_ok:
            record['allow_empty'] = True

        if is_binary:
            record['content'] = blob
        else:
            try:
                text = blob.decode('utf-8')
            except UnicodeDecodeError:
                record['content'] = blob
                record['asset_kind'] = 'skill-asset'
            else:
                if not text.strip() and not is_empty_ok:
                    continue
                record['text'] = text

        seen_targets.add(dedup_key)
        records.append(record)

    return records
