from ..engine.registry import register_rule
from typing import Any, Dict

def split_rule(field: str, value: Any, params: Dict, intermediate: Dict[str, Dict]):
    """
    params: { "length": int, "parts": int (optional) }
    Produces intermediate[field]['part1'], 'part2', ...
    Also updates intermediate[field]['value'] = original or concatenated
    """
    text = value if value is not None else ""
    length = int(params.get("length", 50))
    parts = int(params.get("parts", 0)) or None

    # split by words preserving words
    words = text.split()
    chunks = []
    cur = ""
    for w in words:
        if cur == "":
            cur = w
        elif len(cur) + 1 + len(w) <= length:
            cur = cur + " " + w
        else:
            chunks.append(cur)
            cur = w
    if cur != "":
        chunks.append(cur)

    if parts:
        # ensure exactly parts length by padding with empty strings or truncating
        if len(chunks) < parts:
            chunks.extend([""] * (parts - len(chunks)))
        elif len(chunks) > parts:
            chunks = chunks[:parts]

    # write into intermediate
    for i, chunk in enumerate(chunks, start=1):
        intermediate.setdefault(field, {})
        intermediate[field][f"part{i}"] = chunk

    # set value to first part (or original)
    intermediate.setdefault(field, {})
    intermediate[field]["value"] = text

# register
register_rule("split", split_rule, metadata={"description": "Split string into chunks by max length"})
