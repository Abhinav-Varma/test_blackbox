"""
Blackbox public interface.

Provides:
- transform(data: dict, rules_text: str) -> dict
- transform_from_files(data_path: str, rules_path: str, export_path: Optional[str]) -> dict
"""

from typing import Any, Dict, Optional
import json
import traceback

# Input layer
from src._internal.input_layer.script_reader import read_script_from_string, read_script_from_file
from src._internal.input_layer.json_loader import load_json_string, load_json_file
from src._internal.input_layer.section_splitter import split_sections

# Processing layer
from src._internal.parser.rule_parser import parse_rules
from src._internal.parser.output_parser import parse_output
from src._internal.models.rule_models import RuleList
from src._internal.models.output_models import OutputSpec

# Engine & output
from src._internal.engine.transform_executor import execute_transformation
from src._internal.output_layer.renderer import render_output
from src._internal.output_layer.exporters import export_json

# Ensure rules are imported (so they register). If new rules are added by user,
# they should be imported somewhere before calling transform (or ensure `src._internal.rules` is imported).
import src._internal.rules.split  # noqa: F401
import src._internal.rules.pascal_case  # noqa: F401
import src._internal.rules.camel_case  # noqa: F401
import src._internal.rules.remove_special  # noqa: F401
import src._internal.rules.lookup  # noqa: F401


class BlackboxError(Exception):
    pass


def transform(data: Dict[str, Any], rules_text: str) -> Dict[str, Any]:
    """
    Run the full transformation pipeline.

    Args:
        data: input data as dict
        rules_text: textual rules script (Method 1)

    Returns:
        final output dict (result of render_output)

    Raises:
        BlackboxError on any failure with helpful message inside.
    """
    try:
        # 1. Clean script and split into RULE / OUTPUT lines
        cleaned = read_script_from_string(rules_text)
        rule_lines, output_lines = split_sections(cleaned)

        # 2. Parse
        parsed_rules = parse_rules(rule_lines)
        parsed_output = parse_output(output_lines)

        # 3. Validate via Pydantic models
        rule_list = RuleList(rules=parsed_rules)
        output_spec = OutputSpec(fields=parsed_output)

        # 4. Execute transformations (engine expects list of rule dicts)
        intermediate = execute_transformation(data, rule_list.rules)

        # 5. Render output according to output_spec
        final = render_output(intermediate, output_spec)

        return final

    except Exception as exc:
        # include trace for logs but raise a BlackboxError with a clean message
        tb = traceback.format_exc()
        # Keep message short but include important info
        raise BlackboxError(f"Transformation failed: {exc}\n\nTrace:\n{tb}")


def transform_from_files(data_path: str, rules_path: str, export_path: Optional[str] = None) -> Dict[str, Any]:
    """
    Convenience wrapper: load data/rules from files, run transform, optionally export.
    """
    # load data
    data = load_json_file(data_path)
    rules_text = read_script_from_file(rules_path)

    final = transform(data=data, rules_text="\n".join(rules_text))

    if export_path:
        export_json(final, export_path)

    return final
