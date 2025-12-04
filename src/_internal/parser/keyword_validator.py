VALID_RULE_NAMES = {
    "split",
    "pascal",
    "camel",
    "remove",
    "lookup"
}

def validate_rule_name(name: str):
    """Ensure the rule name is valid."""
    if name not in VALID_RULE_NAMES:
        raise ValueError(
            f"Invalid rule '{name}'. Allowed rules: {sorted(list(VALID_RULE_NAMES))}"
        )
