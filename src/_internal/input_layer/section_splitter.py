from typing import List, Tuple


def split_sections(lines: List[str]) -> Tuple[List[str], List[str]]:
    """
    Given cleaned script lines, split into rule_lines and output_lines.

    RULE lines must start with "RULE" (case-insensitive)
    OUTPUT lines must start with "OUTPUT" (case-insensitive)

    Any other non-empty line will raise ValueError so the user knows their script
    contained unexpected content.
    """
    if lines is None:
        raise ValueError("No script lines provided")

    rule_lines: List[str] = []
    output_lines: List[str] = []

    for line in lines:
        if not line:
            continue
        head = line.strip().split()[0].upper()
        if head == "RULE":
            rule_lines.append(line)
            continue
        if head == "OUTPUT":
            output_lines.append(line)
            continue
        raise ValueError(
            f"Invalid script line (must start with RULE or OUTPUT): '{line}'"
        )

    if len(rule_lines) == 0:
        raise ValueError("Script must contain at least one RULE line.")
    if len(output_lines) == 0:
        raise ValueError("Script must contain at least one OUTPUT line.")

    return rule_lines, output_lines
