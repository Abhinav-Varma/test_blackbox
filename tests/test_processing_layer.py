from src._internal.parser.rule_parser import parse_rules
from src._internal.parser.output_parser import parse_output
from src._internal.models.rule_models import RuleList
from src._internal.models.output_models import OutputSpec


def test_processing_layer():
    # updated strict key-value rule set
    rule_lines = [
        "RULE address split length 50 parts 3",
        "RULE address pascal",
        "RULE pincode lookup details true"
    ]

    output_lines = [
        "OUTPUT line1 = address.part1",
        "OUTPUT line2 = address.part2",
        "OUTPUT state = pincode.state",
        "OUTPUT district = pincode.district",
        "OUTPUT postal = pincode.code"
    ]

    parsed_rules = parse_rules(rule_lines)
    parsed_output = parse_output(output_lines)

    rule_list = RuleList(rules=parsed_rules)
    output_spec = OutputSpec(fields=parsed_output)

    print("\n===== PARSED RULES =====\n")
    print(rule_list.model_dump_json(indent=4))

    print("\n===== PARSED OUTPUT SPEC =====\n")
    print(output_spec.model_dump_json(indent=4))

    assert len(rule_list.rules) == 3
    assert len(output_spec.fields) == 5


if __name__ == "__main__":
    test_processing_layer()
