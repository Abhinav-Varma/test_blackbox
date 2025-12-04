import json
from typing import Any, Dict


def load_json_string(content: str) -> Dict[str, Any]:
    """
    Parse JSON from a string and return a dictionary.
    Raises ValueError on bad JSON.
    """
    if content is None:
        raise ValueError("No JSON content provided")
    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON input: {e}")


def load_json_file(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    return load_json_string(raw)
