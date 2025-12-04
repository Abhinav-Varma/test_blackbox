from typing import List, Dict, Any
from .registry import get_rule
from .intermediate_builder import build_empty_intermediate

def execute_transformation(data: Dict[str, Any], rules: List[Any]) -> Dict[str, Dict[str, Any]]:
    """
    Apply rule list sequentially to the input data.
    Supports both dict-based rules and Pydantic RuleItem objects.
    """

    intermediate = build_empty_intermediate()

    # Raw input preserved
    for k, v in data.items():
        intermediate[k] = {"value": v}

    for rule in rules:

        # --- SUPPORT BOTH Pydantic RuleItem AND dict RULES ---
        if hasattr(rule, "field"):   # RuleItem
            field = rule.field
            rule_name = rule.rule
            params = rule.params or {}
        else:                        # dict
            field = rule.get("field")
            rule_name = rule.get("rule")
            params = rule.get("params", {})

        if field not in intermediate:
            intermediate[field] = {"value": None}

        func = get_rule(rule_name)
        if func is None:
            raise RuntimeError(f"No implementation found for rule '{rule_name}'")

        func(field, intermediate[field].get("value"), params, intermediate)

    return intermediate
