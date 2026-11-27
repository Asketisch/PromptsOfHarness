## 描述 1

The findings artifact id (e.g. "R1-2"), when the review produced one.

## 描述 2

Verification confidence. Omit on an unverified (low-effort) pass.

## 描述 3

Where the finding came from. Defaults to "review".

## 描述 4

Repo-relative path, or the review's "(body)" stand-in for an unanchored finding.

## 描述 5

One sentence stating the defect.

## 描述 6

The concrete trigger and wrong outcome.

## 描述 7

Free-form kebab-case tag ("correctness", "security", "test-coverage", …).

## 描述 8

Which way a Critical fails, from the artifact: "certifies-falsely" (a wrong result presented as correct) or "fails-closed" (refuses, wedges or degrades without a wrong result). Omit when the artifact carries none.

## 描述 9

What a Critical is measured against, from the artifact: "regression" (the merge base handled the trigger correctly) or "new-surface" (the failing path does not exist at the merge base). Omit when the artifact carries none.

## 描述 10

Set ONLY on a re-report after fixes were applied: what happened to this finding. All findings in the call must carry one, or none.

## 描述 11

The fixer's reason — required reading for "skipped".

## 描述 12

The review effort the findings came from.

## 描述 13

The complete findings list, most severe first. An empty array is a valid "nothing found" report.
