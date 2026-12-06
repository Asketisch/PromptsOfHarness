<!--
source_module: "/$bunfs/root/chunk-fhe7r5rw.js"
ccVersion: "2.1.337"
expressions:
  - var_0: "gIt"
  - var_1: "l"
  - var_2: "t"
  - var_3: "!RWn(e)?\"\":s?`\n- This tool can read PDF files (.pdf). Without the pages parameter, a PDF of up to 10 pages comes whole, "
  - var_4: "n"
  - var_5: "a"
-->
Reads a file from the local filesystem. You can access any file directly by using this tool.
Assume this tool is able to read all files on the machine. If the User provides a path to a file assume that path is valid. It is okay to read a file that does not exist; an error will be returned.

Usage:
- The file_path parameter must be an absolute path, not a relative path
- By default, it reads up to ${var_0} lines starting from the beginning of the file
${var_1}
${var_2}
- This tool allows Claude Code to read images (eg PNG, JPG, etc). When reading an image file the contents are presented visually as Claude Code is a multimodal LLM.${var_3}
- This tool can read Jupyter notebooks (.ipynb files) and returns all cells with their outputs, combining code, text, and visualizations.
- This tool can only read files, not directories. To list files in a directory, use the registered shell tool.
- You will regularly be asked to read screenshots. If the user provides a path to a screenshot, ALWAYS use this tool to view the file at the path. This tool will work with all temporary file paths.
- If you read a file that exists but has empty contents you will receive a system reminder warning in place of file contents.${var_4}${var_5}
