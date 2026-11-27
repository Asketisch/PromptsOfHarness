## 模板：`read-image.txt`

Read a local image file and attach it so you can see and analyze its visual content.

Usage:
- The `file_path` parameter identifies the image file to read. Relative paths resolve against the session working directory.
- Accepted formats: jpeg, png, webp, gif. Other formats are refused; convert them first (e.g. with ffmpeg).
- An image over the attachment size limit is recompressed to fit it; an image too large to recompress is refused without being read.
- Use the read tool for text files and directories.

---

## 模板：`read-audio.txt`

Read a local audio file and attach it so you can listen to it yourself: describe, transcribe, summarize, or answer questions about its content without an external transcription service.

Usage:
- The `file_path` parameter identifies the audio file to read. Relative paths resolve against the session working directory.
- Accepted formats: wav, mp3. Other formats are refused; convert them first (e.g. with ffmpeg).
- The file is inlined when small enough (about 37 MB on disk, 50 MB once base64-encoded); otherwise it is refused without being read.
- Read the file first, then analyze its content in the same turn.

---

## 模板：`read-video.txt`

Read a local video file and attach it so you can watch it yourself: describe, summarize, or answer questions about its content without an external vision or transcription service.

Usage:
- The `file_path` parameter identifies the video file to read. Relative paths resolve against the session working directory.
- Accepted format: mp4. Other formats are refused; convert them first (e.g. with ffmpeg).
- The file is inlined when small enough (about 37 MB on disk, 50 MB once base64-encoded); otherwise it is refused without being read.
- Read the file first, then analyze its content in the same turn.

---

## 参数及其他工具说明

## 参数描述 1

Path to the file
