from typing import Any, Dict, List


def resolve_path(intermediate: Dict[str, Dict], path: str) -> Any:
    """
    Resolve dotted path like 'address.part1' or 'pincode.state' against intermediate.
    Returns None if path does not exist.
    """
    if not path:
        return None
    parts = path.split(".")
    if len(parts) == 0:
        return None
    field = parts[0]
    if field not in intermediate:
        return None
    node = intermediate[field]
    # if path is just field name, return node['value'] if exists
    if len(parts) == 1:
        return node.get("value")
    # else descend into subkeys
    cur = node
    for part in parts[1:]:
        if not isinstance(cur, dict):
            return None
        if part not in cur:
            return None
        cur = cur[part]
    return cur


def eval_join(intermediate: Dict[str, Dict], args: List[str]) -> str:
    """
    Evaluate join expression: args is list of tokens, e.g.
    ['address.part1', ', ', 'address.part2']
    For tokens that look like path (contain dot) -> resolve_path; else treat as literal string.
    """
    out_parts = []
    for token in args:
        token = token.strip()
        if token == "":
            out_parts.append("")
            continue
        # detect quoted literal
        if (token.startswith('"') and token.endswith('"')) or (token.startswith("'") and token.endswith("'")):
            out_parts.append(token[1:-1])
            continue
        # if token contains dot, attempt resolve
        if "." in token:
            val = resolve_path(intermediate, token)
            if val is None:
                out_parts.append("")
            else:
                out_parts.append(str(val))
            continue
        # fallback: literal
        out_parts.append(token)
    return "".join(out_parts)
