from ..engine.registry import register_rule
from typing import Any, Dict
import re

def remove_special_rule(field: str, value: Any, params: Dict, intermediate: Dict[str, Dict]):
    s = value if value is not None else ""
    # remove any non-alphanumeric characters
    cleaned = re.sub(r"[^A-Za-z0-9]", "", s)
    intermediate.setdefault(field, {})
    intermediate[field]["value"] = cleaned

register_rule("remove", remove_special_rule, metadata={"description": "Remove non-alphanumeric characters"})
