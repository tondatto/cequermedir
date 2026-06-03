#!/usr/bin/env python3
"""Fix section and paragraph numbering directly in Markdown text.

This script applies numbering rules equivalent to docs/assets/pandoc/number-paragraphs.lua:
- Headings (levels 1 to 6) are renumbered hierarchically:
    - '# '   -> '1. ', '## ' -> '1.1. ', etc.
- Paragraph markers are replaced at line start:
  - '\\p'   -> '<section>.<paragraph>.  '
  - '\\pp'  -> '<section>.<paragraph>.<subparagraph>.  '
  - '\\ppp' -> '<section>.<paragraph>.<subparagraph>.<subsubparagraph>.  '

The output remains valid Markdown and keeps heading markers so Pandoc still treats
sections as headings.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEADER_RE = re.compile(r"^(\s*)(#{1,6})\s+(.*?)(\s*)$")
HEADER_NUMBER_RE = re.compile(r"^(?:(?:\d+(?:\.\d+)*\.?)\s+)+(.*)$")
MARKER_P_RE = re.compile(r"^(\s*)\\p(?:\s+|$)(.*)$")
MARKER_PP_RE = re.compile(r"^(\s*)\\pp(?:\s+|$)(.*)$")
MARKER_PPP_RE = re.compile(r"^(\s*)\\ppp(?:\s+|$)(.*)$")
NUMBERED_P_RE = re.compile(r"^(\s*)\d+\.\d+\.(?:\s+|$)(.*)$")
NUMBERED_PP_RE = re.compile(r"^(\s*)\d+\.\d+\.\d+\.(?:\s+|$)(.*)$")
NUMBERED_PPP_RE = re.compile(r"^(\s*)\d+\.\d+\.\d+\.\d+\.(?:\s+|$)(.*)$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Read a Markdown file that uses #, \\p, \\pp and \\ppp markers and "
            "write a new Markdown file with fixed numbering in the text."
        )
    )
    parser.add_argument("input_file", help="Path to the source Markdown file.")
    parser.add_argument(
        "output_file",
        nargs="?",
        help="Path to the output Markdown file. Omit when using --in-place.",
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="Overwrite input file with renumbered content.",
    )
    return parser.parse_args()


def split_front_matter(lines: list[str]) -> tuple[list[str], list[str]]:
    """Return (front_matter_lines, body_lines)."""
    if not lines or lines[0].strip() != "---":
        return [], lines

    front_matter = [lines[0]]
    index = 1
    while index < len(lines):
        front_matter.append(lines[index])
        if lines[index].strip() == "---":
            return front_matter, lines[index + 1 :]
        index += 1

    # Unclosed front matter; keep file unchanged semantics.
    return [], lines


def number_markdown_body(lines: list[str]) -> list[str]:
    section = 0
    paragraph = 0
    subparagraph = 0
    subsubparagraph = 0

    in_fenced_code = False
    heading_counters = [0] * 6
    output: list[str] = []

    for original_line in lines:
        line = original_line
        stripped = line.lstrip()

        # Keep fenced code blocks untouched.
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fenced_code = not in_fenced_code
            output.append(line)
            continue

        if in_fenced_code:
            output.append(line)
            continue

        header_match = HEADER_RE.match(line)
        if header_match:
            indent, hashes, text, trailing = header_match.groups()
            level = len(hashes)
            heading_counters[level - 1] += 1
            for i in range(level, 6):
                heading_counters[i] = 0

            normalized_text = text.strip()
            if normalized_text.endswith("\\n"):
                normalized_text = normalized_text[:-2].rstrip()
            numbered_header_match = HEADER_NUMBER_RE.match(normalized_text)
            if numbered_header_match:
                normalized_text = numbered_header_match.group(1).strip()

            number = ".".join(str(n) for n in heading_counters[:level] if n > 0)
            output.append(f"{indent}{hashes} {number}. {normalized_text}{trailing}")

            if level == 1:
                section = heading_counters[0]
                paragraph = 0
                subparagraph = 0
                subsubparagraph = 0

            continue

        ppp_match = MARKER_PPP_RE.match(line)
        if ppp_match:
            indent, content = ppp_match.groups()
            subsubparagraph += 1
            number = f"{section}.{paragraph}.{subparagraph}.{subsubparagraph}."
            output.append(f"{indent}{number}  {content.lstrip()}\n")
            continue

        numbered_ppp_match = NUMBERED_PPP_RE.match(line)
        if numbered_ppp_match:
            indent, content = numbered_ppp_match.groups()
            subsubparagraph += 1
            number = f"{section}.{paragraph}.{subparagraph}.{subsubparagraph}."
            output.append(f"{indent}{number}  {content.lstrip()}\n")
            continue

        pp_match = MARKER_PP_RE.match(line)
        if pp_match:
            indent, content = pp_match.groups()
            subparagraph += 1
            subsubparagraph = 0
            number = f"{section}.{paragraph}.{subparagraph}."
            output.append(f"{indent}{number}  {content.lstrip()}\n")
            continue

        numbered_pp_match = NUMBERED_PP_RE.match(line)
        if numbered_pp_match:
            indent, content = numbered_pp_match.groups()
            subparagraph += 1
            subsubparagraph = 0
            number = f"{section}.{paragraph}.{subparagraph}."
            output.append(f"{indent}{number}  {content.lstrip()}\n")
            continue

        p_match = MARKER_P_RE.match(line)
        if p_match:
            indent, content = p_match.groups()
            paragraph += 1
            subparagraph = 0
            subsubparagraph = 0
            number = f"{section}.{paragraph}."
            output.append(f"{indent}{number}  {content.lstrip()}\n")
            continue

        numbered_p_match = NUMBERED_P_RE.match(line)
        if numbered_p_match:
            indent, content = numbered_p_match.groups()
            paragraph += 1
            subparagraph = 0
            subsubparagraph = 0
            number = f"{section}.{paragraph}."
            output.append(f"{indent}{number}  {content.lstrip()}\n")
            continue

        output.append(line)

    return output


def main() -> None:
    args = parse_args()

    input_path = Path(args.input_file).expanduser().resolve()

    if args.in_place:
        if args.output_file:
            sys.exit("Do not provide output_file when using --in-place.")
        output_path = input_path
    else:
        if not args.output_file:
            sys.exit("output_file is required unless --in-place is used.")
        output_path = Path(args.output_file).expanduser().resolve()

    if not input_path.exists():
        sys.exit(f"Input file not found: {input_path}")

    text = input_path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=False)

    front_matter, body = split_front_matter(lines)
    numbered_body = number_markdown_body(body)

    # Preserve a trailing newline at EOF.
    final_lines = front_matter + numbered_body
    output_text = "\n".join(line.rstrip("\n") for line in final_lines) + "\n"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output_text, encoding="utf-8")


if __name__ == "__main__":
    main()
