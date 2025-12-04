from src.blackbox.interface import transform
from src._internal.input_layer.json_loader import load_json_string

# ensure rules modules are imported to register rules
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

def test_blackbox_transform():
    data = load_json_string(INPUT_JSON)
    final = transform(data, RULE_SCRIPT)

    assert isinstance(final, dict)
    assert "address_line_1" in final
    assert "formatted_name" in final
    assert final["state"] == "Karnataka"
    assert final["district"] == "Bangalore Urban"
    assert final["full_address"] != ""
    print("Blackbox transform result sample:", final)
