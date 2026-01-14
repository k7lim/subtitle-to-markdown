# srt2md.py

A simple Python script that converts SRT (SubRip) subtitle files into Markdown format.

## Requirements

- Python 3.6+

## Usage

```bash
# Single file
python3 srt2md.py subtitle.srt

# Multiple files
python3 srt2md.py file1.srt file2.srt file3.srt

# All SRT files in current directory
python3 srt2md.py *.srt
```

Output files are created in the same directory with `.md` extension.

## Example

**Input:** `example.srt`
```
1
00:00:01,000 --> 00:00:04,000
Hello, how are you?

2
00:00:05,500 --> 00:00:08,200
I'm fine, thanks!

3
00:00:09,000 --> 00:00:12,000
<i>Whispered text here</i>
```

**Output:** `example.md`
```markdown
# example

---

> Hello, how are you?

> I'm fine, thanks!

> Whispered text here
```

## SRT Format Reference

SRT files consist of sequential subtitle blocks:

```
[index]
[start time] --> [end time]
[subtitle text]
[blank line]
```

- **Index**: Sequential number starting from 1
- **Timestamps**: `HH:MM:SS,mmm` format (hours:minutes:seconds,milliseconds)
- **Text**: Can span multiple lines; may include HTML-style tags (`<i>`, `<b>`, etc.)
- **Separator**: Blank line between entries

## What the Script Does

1. Parses each SRT block
2. Extracts the dialog text (ignores index and timestamps)
3. Strips HTML-style formatting tags
4. Outputs each line as a Markdown blockquote
5. Handles common text encodings (UTF-8, Latin-1, CP1252)
