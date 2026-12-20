
def parse_markdown_headers(text):
    result = []
    i = 0

    while i < len(text):

        if text[i] == '#':
            count = 0

            while i < len(text) and text[i] == '#':
                count += 1
                i += 1

            if i < len(text) and text[i] == ' ' and count <= 2:
                i += 1
                header = ""

                while i < len(text) and text[i] != '\n':
                    header += text[i]
                    i += 1

                if count == 1:
                    header = header.upper()
                    result.append(header + '\n')
                    result.append('=' * len(header))

                else:
                    result.append(header + '\n')
                    result.append('-' * len(header))

            else:
                result.append('#' * count)

        else:
            result.append(text[i])
            i += 1

    return ''.join(result)


text = "# Main Title\nContent here\n## Subsection"
print(parse_markdown_headers(text))
