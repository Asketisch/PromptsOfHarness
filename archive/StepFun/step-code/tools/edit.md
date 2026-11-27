Exact text for one targeted replacement. It must be unique in the original file and must not overlap with any other edits[].oldText in the same call.

---

One or more targeted replacements. Each edit is matched against the original file, not incrementally. Do not include overlapping or nested edits. If two changes touch the same block or nearby lines, merge them into one edit instead.

---

Edit a single file using exact text replacement. Every edits[].oldText must match a unique, non-overlapping region of the original file. If two changes affect the same block or nearby lines, merge them into one edit instead of emitting overlapping edits. Do not include large unchanged regions just to connect distant changes.

---

## 描述 1

Exact text for one targeted replacement. It must be unique in the original file and must not overlap with any other edits[].oldText in the same call.

## 描述 2

Replacement text for this targeted edit.

## 描述 3

Path to the file to edit (relative or absolute)

## 描述 4

One or more targeted replacements. Each edit is matched against the original file, not incrementally. Do not include overlapping or nested edits. If two changes touch the same block or nearby lines, merge them into one edit instead.

## 描述 5

Edit a single file using exact text replacement. Every edits[].oldText must match a unique, non-overlapping region of the original file. If two changes affect the same block or nearby lines, merge them into one edit instead of emitting overlapping edits. Do not include large unchanged regions just to connect distant changes.
