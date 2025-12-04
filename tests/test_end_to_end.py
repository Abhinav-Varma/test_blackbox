from src._internal.input_layer.script_reader import read_script_from_string
from src._internal.input_layer.section_splitter import split_sections
from src._internal.input_layer.json_loader import load_json_string

from src._internal.parser.rule_parser import parse_rules
from src._internal.parser.output_parser import parse_output
from src._internal.models.rule_models import RuleList
from src._internal.models.output_models import OutputSpec

from src._internal.engine.transform_executor import execute_transformation
from src._internal.output_layer.renderer import render_output

# Ensure rule modules are imported (so they register)
import src._internal.rules.split  # noqa: F401
import src._internal.rules.pascal_case  # noqa: F401
import src._internal.rules.camel_case  # noqa: F401
import src._internal.rules.remove_special  # noqa: F401
import src._internal.rules.lookup  # noqa: F401

RULE_SCRIPT = """
RULE address split length 50 parts 3
RULE name pascal
RULE email remove characters true
RULE city camel
RULE pincode lookup details true

OUTPUT address_line_1 = address.part1
OUTPUT address_line_2 = address.part2
OUTPUT formatted_name = name
OUTPUT cleaned_email = email.value
OUTPUT city_formatted = city.value
OUTPUT state = pincode.state
OUTPUT district = pincode.district
OUTPUT full_address = join address.part1 ", " address.part2
"""

INPUT_JSON = """
{
    "address": "123 Sample Road, Some Long Layout, Near Big Park, Bangalore, Karnataka, India",
    "name": "john doe",
    "email": "john.doe!@example.com",
    "city": "bangalore south",
    "pincode": "560100"
}
"""

def test_end_to_end():
    # Input layer
    cleaned = read_script_from_string(RULE_SCRIPT)
    rule_lines, output_lines = split_sections(cleaned)
    data = load_json_string(INPUT_JSON)

    # Processing layer
    parsed_rules = parse_rules(rule_lines)
    parsed_output = parse_output(output_lines)

    # Optionally validate via pydantic
    rule_list = RuleList(rules=parsed_rules)
    output_spec = OutputSpec(fields=parsed_output)

    # Engine
    intermediate = execute_transformation(data, rule_list.rules)

    # Output render
    final = render_output(intermediate, output_spec)

    # Assertions
    assert "address_line_1" in final
    assert "formatted_name" in final
    assert final["formatted_name"] != ""
    assert final["state"] == "Karnataka"
    assert "full_address" in final

    print("End-to-end final output:")
    import json
    print(json.dumps(final, indent=2))
