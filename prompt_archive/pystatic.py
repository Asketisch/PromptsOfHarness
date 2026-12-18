"""Static (never executing) readers for Python sources, built on the `ast` module.

Upstream harnesses are parsed, never imported: `ast.parse` only builds a syntax
tree, so no upstream code runs while the archive is built.
"""
from __future__ import annotations

import ast


def parse(source: str) -> ast.Module:
    """Parse a Python source file into a syntax tree."""
    return ast.parse(source)


def literal_text(node: ast.AST) -> str:
    """Render a Python string expression.

    Plain string constants return their value. Formatted (f) strings keep each
    interpolation as a verbatim `{expression}` placeholder, because the value is
    only known at runtime.
    """
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        parts: list[str] = []
        for value in node.values:
            if isinstance(value, ast.Constant) and isinstance(value.value, str):
                parts.append(value.value)
            else:
                parts.append('{' + _interpolation_name(value) + '}')
        return ''.join(parts)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left = literal_text(node.left)
        right = literal_text(node.right)
        if left and right:
            return left + right
    return ''


def _interpolation_name(node: ast.AST) -> str:
    """Return the source name of an f-string interpolation."""
    if isinstance(node, ast.FormattedValue):
        expression = node.value
        if isinstance(expression, ast.Name):
            return expression.id
        return ast.unparse(expression)
    return ast.unparse(node)


def module_assignments(source: str) -> dict[str, ast.AST]:
    """Map module-level assignment targets to their value nodes."""
    result: dict[str, ast.AST] = {}
    for node in parse(source).body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    result[target.id] = node.value
        elif (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.value is not None
        ):
            result[node.target.id] = node.value
    return result


def module_string_constants(source: str) -> dict[str, str]:
    """Return the module-level string constants, keyed by name."""
    result: dict[str, str] = {}
    for name, node in module_assignments(source).items():
        text = literal_text(node)
        if text:
            result[name] = text
    return result


def module_string_dicts(source: str) -> dict[str, dict[str, str]]:
    """Return the module-level dicts whose values are all string literals."""
    result: dict[str, dict[str, str]] = {}
    for name, node in module_assignments(source).items():
        if not isinstance(node, ast.Dict):
            continue
        entries: dict[str, str] = {}
        for key, value in zip(node.keys, node.values):
            if isinstance(key, ast.Constant) and isinstance(key.value, str):
                text = literal_text(value)
                if text:
                    entries[key.value] = text
        if entries:
            result[name] = entries
    return result


def class_definitions(source: str) -> dict[str, ast.ClassDef]:
    """Return the module-level class definitions, keyed by name."""
    return {
        node.name: node
        for node in parse(source).body
        if isinstance(node, ast.ClassDef)
    }


def class_bases(class_def: ast.ClassDef) -> list[str]:
    """Return the source text of a class's base classes."""
    return [ast.unparse(base) for base in class_def.bases]


def class_attributes(class_def: ast.ClassDef) -> dict[str, ast.AST]:
    """Return a class's own assignments (not inherited), keyed by name."""
    result: dict[str, ast.AST] = {}
    for node in class_def.body:
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    result[target.id] = node.value
        elif (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.value is not None
        ):
            result[node.target.id] = node.value
    return result


def class_fields(class_def: ast.ClassDef) -> list[tuple[str, ast.AST, ast.AST | None]]:
    """Return a class's annotated fields as (name, annotation, value) triples."""
    fields: list[tuple[str, ast.AST, ast.AST | None]] = []
    for node in class_def.body:
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            fields.append((node.target.id, node.annotation, node.value))
    return fields


def type_arguments(source: str, class_name: str) -> list[str]:
    """Return the type arguments of the `BaseTool[...]` base of a class."""
    class_def = class_definitions(source).get(class_name)
    if class_def is None:
        return []
    for base in class_def.bases:
        if not isinstance(base, ast.Subscript):
            continue
        origin = ast.unparse(base.value)
        if 'BaseTool' not in origin:
            continue
        slice_node = base.slice
        elements = slice_node.elts if isinstance(slice_node, ast.Tuple) else [slice_node]
        return [ast.unparse(element) for element in elements]
    return []
