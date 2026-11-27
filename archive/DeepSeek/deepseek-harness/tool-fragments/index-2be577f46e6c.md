## 描述 1

Get absolute paths to bundled Python and library directories, plus bundled Python distribution versions. Node.js and pnpm paths are included when the payload provides them. Python includes numpy, pandas, python-docx, python-pptx, openpyxl, Pillow, lxml, and XlsxWriter. Use these libraries for Office files unless the user or workspace instructions select another environment. When Node.js and pnpm paths are returned, run pnpm with that Node executable and pnpm script path. This does not change PATH or package-manager settings.

## 描述 2

Absent when the payload ships no Node.js.

## 描述 3

Absent when the payload ships no pnpm.

## 描述 4

Bundled distribution names and versions recorded in runtime.json; excludes user-installed additions.
