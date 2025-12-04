from .keyword_validator import validate_rule_name
from .param_extractor import extract_params


def parse_rule_line(line: str) -> dict:
    """
    Parse a single RULE line, e.g.:
        RULE address split length 50 parts 3
    Returns a dict:
        {
            "field": "address",
            "rule": "split",
            "params": { "length": 50, "parts": 3 }
        }
    """
    raw_tokens = line.strip().split()
    if len(raw_tokens) < 3:
        raise ValueError(f"Invalid RULE line: '{line}'")

    if raw_tokens[0].upper() != "RULE":
        raise ValueError(f"Line does not start with RULE: '{line}'")

    field = raw_tokens[1]
    rule_name = raw_tokens[2]

    validate_rule_name(rule_name)

    params = extract_params(raw_tokens[3:]) if len(raw_tokens) > 3 else {}

    return {
        "field": field,
        "rule": rule_name,
        "params": params
    }


def parse_rules(lines: list[str]) -> list[dict]:
    return [parse_rule_line(line) for line in lines]
