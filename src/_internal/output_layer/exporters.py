import json
from typing import Any, Dict
from pathlib import Path


def export_json(data: Dict[str, Any], path: str, indent: int = 2) -> None:
    """
    Dumps the final JSON to the given path.
    """
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)
