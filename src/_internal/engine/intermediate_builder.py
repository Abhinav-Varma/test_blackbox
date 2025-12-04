from typing import Any, Dict

def build_empty_intermediate() -> Dict[str, Dict[str, Any]]:
    """
    Creates an empty intermediate structure.
    Each field will map to a dict. Example:
    {
      "address": {"value": "raw", "part1": "...", "part2": "..."},
      "pincode": {"value": "560100", "state": "..."}
    }
    """
    return {}
