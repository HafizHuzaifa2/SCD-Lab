"""Markdown heading conversion utility from Lab 3."""


def parse_markdown_headers(markdown_text: str) -> str:
    """Convert level-one and level-two Markdown headings to underlined text.

    Level-one headings become uppercase with '=' underlines. Level-two
    headings keep their text and receive '-' underlines. Other lines remain
    unchanged.
    """
    converted_lines: list[str] = []

    for line in markdown_text.splitlines():
        if line.startswith("# ") and not line.startswith("### "):
            heading = line[2:].upper()
            converted_lines.extend((heading, "=" * len(heading)))
        elif line.startswith("## ") and not line.startswith("### "):
            heading = line[3:]
            converted_lines.extend((heading, "-" * len(heading)))
        else:
            converted_lines.append(line)

    result = "\n".join(converted_lines)
    if markdown_text.endswith("\n"):
        result += "\n"
    return result


def main() -> None:
    sample_text = "# Main Title\nContent here\n## Subsection"
    print(parse_markdown_headers(sample_text))


if __name__ == "__main__":
    main()
