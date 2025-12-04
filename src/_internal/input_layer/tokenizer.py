from typing import List


def tokenize_line(line: str) -> List[str]:
    """
    Very small tokenizer that splits a line by whitespace.
    Used later by the parser.
    """
    if line is None:
        return []
    return line.strip().split()
