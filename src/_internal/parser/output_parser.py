def parse_output_line(line: str) -> dict:
    """
    Parse:
        OUTPUT name = address.part1
    into:
        { "target": "name", "expression": "address.part1" }
    """
    raw = line.strip()

    if not raw.startswith("OUTPUT "):
        raise ValueError(f"Invalid OUTPUT line: '{line}'")

    content = raw[len("OUTPUT "):]

    if "=" not in content:
        raise ValueError(f"OUTPUT line missing '=' : '{line}'")

    target, expr = content.split("=", 1)

    return {
        "target": target.strip(),
        "expression": expr.strip()
    }


def parse_output(lines: list[str]) -> list[dict]:
    return [parse_output_line(line) for line in lines]
