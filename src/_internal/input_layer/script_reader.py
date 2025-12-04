from typing import List


def read_script_from_string(script: str) -> List[str]:
    """
    Read script text and return cleaned lines.
    - strips whitespace
    - removes empty lines
    - removes inline comments starting with '#'
    """
    lines = script.splitlines()
    cleaned: List[str] = []
    for raw in lines:
        if raw is None:
            continue
        line = raw.strip()
        if not line:
            continue
        # Remove comment portion starting with '#'
        if "#" in line:
            line = line.split("#", 1)[0].strip()
            if not line:
                continue
        cleaned.append(line)
    return cleaned


def read_script_from_file(path: str) -> List[str]:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    return read_script_from_string(content)
