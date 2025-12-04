from typing import Dict, Any
import shlex

from ..engine.output_evaluator import resolve_path, eval_join
from ..models.output_models import OutputSpec


def _is_join_expression(expr: str) -> bool:
    return expr.strip().lower().startswith("join ")


def _parse_join_args(expr: str):
    """
    Given an expression string starting with 'join ', parse arguments using shlex
    so quoted separators are preserved as single tokens.
    e.g. expr = 'join address.part1 ", " address.part2'
    -> returns ['address.part1', ', ', 'address.part2']
    """
    # remove 'join ' prefix
    rest = expr.strip()[5:]
    # use shlex to split respecting quotes
    try:
        tokens = shlex.split(rest)
    except Exception:
        # fallback naïve split
        tokens = rest.split()
    return tokens


def evaluate_expression(intermediate: Dict[str, Dict[str, Any]], expression: str):
    """
    Evaluate a single output expression against the intermediate object.
    Supported forms:
      - dotted path: 'address.part1' -> resolve_path
      - join expression: 'join a ", " b' -> eval_join
      - literal string in quotes: '"Hello, world"' -> returns Hello, world
      - direct field name: 'address' -> resolve_path('address')
    """
    if expression is None:
        return None

    expr = expression.strip()

    # quoted literal
    if (expr.startswith('"') and expr.endswith('"')) or (expr.startswith("'") and expr.endswith("'")):
        return expr[1:-1]

    # join expression
    if _is_join_expression(expr):
        args = _parse_join_args(expr)
        return eval_join(intermediate, args)

    # dotted path or direct field
    # try resolve_path; if None, return empty string
    val = resolve_path(intermediate, expr)
    # If resolve_path returns None, but expression is a literal without dot, try returning empty string
    if val is None:
        return ""
    return val


def render_output(intermediate: Dict[str, Dict[str, Any]], output_spec: OutputSpec) -> Dict[str, Any]:
    """
    Builds final output JSON according to OutputSpec (validated).
    - intermediate: the engine's intermediate structure
    - output_spec: pydantic OutputSpec model
    Returns: dict (final JSON)
    """
    final: Dict[str, Any] = {}
    for field in output_spec.fields:
        value = evaluate_expression(intermediate, field.expression)
        final[field.target] = value
    return final
