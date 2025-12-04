from ..engine.registry import register_rule
from typing import Any, Dict
import re

def camel_case_rule(field: str, value: Any, params: Dict, intermediate: Dict[str, Dict]):
    s = value if value is not None else ""
    parts = re.findall(r"[A-Za-z0-9]+", s)
    if not parts:
        out = ""
    else:
        first = parts[0].lower()
        rest = "".join(p.capitalize() for p in parts[1:])
        out = first + rest
    intermediate.setdefault(field, {})
    intermediate[field]["value"] = out

register_rule("camel", camel_case_rule, metadata={"description": "camelCase converter"})
