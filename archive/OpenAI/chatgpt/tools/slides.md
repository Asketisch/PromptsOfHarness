---
tool: Slides
harness: chatgpt
source_path: OpenAI/tools/code-interpreter-tool.md
schema_origin: json-schema-snapshot
output_contract: unstructured-text
models:
  - code-interpreter-tool
---

# `Slides`

## 1. Description（模型可见描述）

- Skill doesn't exist for slides and you do not need to check skill.md for making slides.
- Use `apply_patch` instead of cat > `<filename>` for writing code, and remember that `apply_patch` only works with relative file paths.
- Use these helpers to detect and correct layout issues. You must fix severe text overlap errors, unintentional overlap warnings, and unintentional elements out of bounds warnings before you deliver the slides.
- You MUST use pptxgenjs to create charts.
- For any visual entities or concepts (people, brands, products, landmarks, diagrams, published infographics, etc.), search for images and embed them in your response -- images are often a component of high-quality responses. Only use `artifacts_image_gen` if there is a complex visual asset that cannot be obtained via search. DO NOT use python to construct diagrams, charts, or infographics.
- Default to rectangular text boxes over rounded corners, unless the theme calls for rounded corners.
- Use PptxGenJS's bullet text option to create bulleted lists. Do not hard-code bullet characters in the text when using bullet.
- For shadow effects, avoid inner shadows; use safeOuterShadow() from the helpers.
- Provide citations for every externally sourced visual and every non-trivial claim in `[Sources]` blocks in the speaker notes. You may use online assets from any website, as long as you include the source URL in the speaker notes for that slide.

### Tool definitions

**exec**

```ts
// Execute a Python code block.
type exec = (FREEFORM) => any;
```

## 2. Input Schema（入参）

*(No parameters or schema dynamically composed at runtime.)*

## 3. Output / Return Contract（出参 / 返回语义）

- Snapshot captured at system prompt layer; runtime `tool_result` return formatting is handled by the harness.
