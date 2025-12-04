def extract_params(tokens: list[str]) -> dict:
    """
    Extracts strict key-value parameters.
    Example:
        ["length", "50", "parts", "3"]
        -> { "length": 50, "parts": 3 }

    Raises error if odd number of tokens.
    """
    if not tokens:
        return {}

    if len(tokens) % 2 != 0:
        raise ValueError(
            f"Invalid parameter structure. Expected key value pairs. Got: {tokens}"
        )

    params = {}

    for i in range(0, len(tokens), 2):
        key = tokens[i]
        value = tokens[i + 1]

        # Convert numeric strings to int
        if isinstance(value, str) and value.isdigit():
            value = int(value)

        # Convert basic boolean text
        if value in ("true", "false", "True", "False"):
            value = value.lower() == "true"

        params[key] = value

    return params
