#!/usr/bin/env python3
"""Convert SRT subtitle files to Markdown dialog format."""

import re
import sys
from pathlib import Path


def parse_srt(content):
    """Parse SRT content into list of subtitle entries."""
    # SRT format:
    # 1. Index number
    # 2. Timestamp: HH:MM:SS,mmm --> HH:MM:SS,mmm
    # 3. Text (can be multiple lines)
    # 4. Blank line

    entries = []
    blocks = re.split(r'\n\n+', content.strip())

    for block in blocks:
        lines = block.strip().split('\n')
        if len(lines) >= 3:
            # Skip index (lines[0]) and timestamp (lines[1])
            # Collect dialog text (remaining lines)
            text = ' '.join(lines[2:])
            # Clean up HTML-style tags like <i>, </i>
            text = re.sub(r'<[^>]+>', '', text)
            if text.strip():
                entries.append(text.strip())

    return entries


def srt_to_markdown(srt_path):
    """Convert an SRT file to Markdown."""
    path = Path(srt_path)

    # Try common encodings
    for encoding in ['utf-8', 'latin-1', 'cp1252']:
        try:
            content = path.read_text(encoding=encoding)
            break
        except UnicodeDecodeError:
            continue
    else:
        print(f"Error: Could not decode {srt_path}", file=sys.stderr)
        return None

    entries = parse_srt(content)

    # Build markdown
    title = path.stem.replace('-', ' ').replace('.', ' ')
    md_lines = [f"# {title}", "", "---", ""]

    for entry in entries:
        md_lines.append(f"> {entry}")
        md_lines.append("")

    return '\n'.join(md_lines)


def main():
    if len(sys.argv) < 2:
        print("Usage: srt2md.py <file.srt> [file2.srt ...]")
        print("       srt2md.py *.srt")
        sys.exit(1)

    for srt_file in sys.argv[1:]:
        path = Path(srt_file)
        if not path.exists():
            print(f"Skipping: {srt_file} not found", file=sys.stderr)
            continue

        md_content = srt_to_markdown(path)
        if md_content:
            out_path = path.with_suffix('.md')
            out_path.write_text(md_content, encoding='utf-8')
            print(f"Created: {out_path}")


if __name__ == '__main__':
    main()
