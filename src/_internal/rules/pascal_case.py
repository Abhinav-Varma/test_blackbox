from ..engine.registry import register_rule
from typing import Any, Dict

def pascal_case_rule(field: str, value: Any, params: Dict, intermediate: Dict[str, Dict]):
    s = value if value is not None else ""
    # split on whitespace and non-alphanum, keep alnum parts
    import re
    parts = re.findall(r"[A-Za-z0-9]+", s)
    out = "".join(p.capitalize() for p in parts)
    intermediate.setdefault(field, {})
    intermediate[field]["value"] = out

register_rule("pascal", pascal_case_rule, metadata={"description": "PascalCase converter"})
