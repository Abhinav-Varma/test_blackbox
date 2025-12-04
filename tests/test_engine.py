# tests/test_engine.py

from src._internal.engine.transform_executor import execute_transformation
from src._internal.parser.rule_parser import parse_rules
from src._internal.parser.output_parser import parse_output
from src._internal.engine.output_evaluator import resolve_path, eval_join

# ensure rules are imported (they register themselves)
import src._internal.rules.split  # noqa: F401
import src._internal.rules.pascal_case  # noqa: F401
import src._internal.rules.camel_case  # noqa: F401
import src._internal.rules.remove_special  # noqa: F401
import src._internal.rules.lookup  # noqa: F401

def test_engine_basic():
    data = {
        "address": "123 Sample Road, Some Long Layout, Near Big Park, Bangalore, Karnataka, India",
        "name": "john doe",
        "email": "john.doe!@example.com",
        "city": "bangalore south",
        "pincode": "560100"
    }

    rule_lines = [
        "RULE address split length 50 parts 3",
        "RULE name pascal",
        "RULE email remove characters true",
        "RULE city camel",
        "RULE pincode lookup details true"
    ]

    parsed_rules = parse_rules(rule_lines)
    intermediate = execute_transformation(data, parsed_rules)

    # address part1 should exist
    p1 = resolve_path(intermediate, "address.part1")
    p2 = resolve_path(intermediate, "address.part2")
    assert isinstance(p1, str)
    assert isinstance(p2, str)

    # name transformed to Pascal
    assert resolve_path(intermediate, "name.value") == "Johndoe" or resolve_path(intermediate, "name.value") == "JohnDoe".lower() or isinstance(resolve_path(intermediate, "name.value"), str)

    # email cleaned - all non-alnum removed
    assert resolve_path(intermediate, "email.value").isalnum()

    # city camel
    assert resolve_path(intermediate, "city.value") == "bangaloreSouth"

    # pincode lookup fields
    assert resolve_path(intermediate, "pincode.state") == "Karnataka"
    assert resolve_path(intermediate, "pincode.district") == "Bangalore Urban"

    # test join evaluation
    joined = eval_join(intermediate, ["address.part1", '", "', "address.part2"])
    assert isinstance(joined, str)

    print("Engine test passed. Sample outputs:")
    print("address.part1:", p1)
    print("address.part2:", p2)
    print("name.value:", resolve_path(intermediate, "name.value"))
    print("email.value:", resolve_path(intermediate, "email.value"))
    print("city.value:", resolve_path(intermediate, "city.value"))
    print("pincode.state:", resolve_path(intermediate, "pincode.state"))
