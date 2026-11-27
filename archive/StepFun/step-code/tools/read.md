Read the contents of a file. Supports text files and images (jpg, png, gif, webp, bmp). Images are sent as attachments. For text files, output is truncated to ${DEFAULT_MAX_LINES} lines or ${DEFAULT_MAX_BYTES / 1024}KB (whichever is hit first). Use offset/limit for large files. When you need the full file, continue with offset until complete.

---

## 描述 1

Path to the file to read (relative or absolute)

## 描述 2

Line number to start reading from (1-indexed)

## 描述 3

Maximum number of lines to read
