from typing import Callable, Dict, Any

# registry maps rule_name -> function
# rule function signature: fn(field: str, value: Any, params: dict, intermediate: dict) -> None (mutates intermediate)
_RULE_REGISTRY: Dict[str, Callable] = {}
_RULE_METADATA: Dict[str, dict] = {}

def register_rule(name: str, func: Callable, metadata: dict | None = None):
    """
    Register a rule implementation.
    Use this in rule module top-level to register.
    """
    if name in _RULE_REGISTRY:
        raise RuntimeError(f"Rule '{name}' already registered")
    _RULE_REGISTRY[name] = func
    _RULE_METADATA[name] = metadata or {}

def get_rule(name: str):
    return _RULE_REGISTRY.get(name)

def list_rules():
    return list(_RULE_REGISTRY.keys())
