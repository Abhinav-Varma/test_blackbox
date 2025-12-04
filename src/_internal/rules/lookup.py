from ..engine.registry import register_rule
from typing import Any, Dict
import csv
import os
from pathlib import Path

# Path to the CSV file (adjust as needed)
# Assumes pincodes.csv is in the same package folder as this file.
_CSV_PATH = Path(__file__).with_name("pincodes.csv")


def _load_pincode_db(csv_path: Path) -> Dict[str, Dict[str, str]]:
    """
    Load pincodes from CSV into a dictionary:
    {
        "560100": {"state": "...", "district": "...", "code": "560100"},
        ...
    }
    """
    if not csv_path.exists():
        raise FileNotFoundError(f"Pincode CSV not found at: {csv_path}")

    db: Dict[str, Dict[str, str]] = {}

    with csv_path.open(mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        # Expected columns in the CSV: Pincode, District, StateName
        for row in reader:
            code = str(row.get("Pincode", "")).strip()
            if not code:
                continue

            state = (row.get("StateName") or "").strip()
            district = (row.get("District") or "").strip()

            # Match the existing structure exactly
            db[code] = {
                "state": state,
                "district": district,
                "code": code,
            }

    return db


# pincode data loaded from CSV instead of hard-coded
_PINCODE_DB = _load_pincode_db(_CSV_PATH)


def lookup_rule(field: str, value: Any, params: Dict, intermediate: Dict[str, Dict]):
    code = str(value) if value is not None else ""
    data = _PINCODE_DB.get(code, {})

    # ensure field exists in intermediate
    intermediate.setdefault(field, {})

    # write lookup fields into intermediate[field]
    # (same behavior as your current version)
    for k, v in data.items():
        intermediate[field][k] = v

    # keep original value exactly as before
    intermediate[field]["value"] = code


register_rule("lookup", lookup_rule, metadata={"description": "Pincode lookup (CSV DB)"})
