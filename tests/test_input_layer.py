from src._internal.input_layer.script_reader import read_script_from_string
from src._internal.input_layer.section_splitter import split_sections
from src._internal.input_layer.json_loader import load_json_string

RULE_SCRIPT = """
# Transformation rules
RULE address split length 50 parts 3
RULE address pascal
RULE pincode lookup details true

# Output structure
OUTPUT line1 = address.part1
OUTPUT line2 = address.part2
OUTPUT state = pincode.state
OUTPUT district = pincode.district
OUTPUT postal = pincode.code
"""

INPUT_JSON = """
{
    "address": "123 Sample Street, Bangalore",
    "pincode": "560100"
}
"""

def run_input_layer_demo():
    cleaned = read_script_from_string(RULE_SCRIPT)
    rule_lines, output_lines = split_sections(cleaned)
    data = load_json_string(INPUT_JSON)

    final = {
        "data": data,
        "rules_raw": rule_lines,
        "output_raw": output_lines
    }

    print("\n===== CLEANED SCRIPT LINES =====")
    for l in cleaned:
        print(l)
    print("\n===== RULE LINES =====")
    for l in rule_lines:
        print(l)
    print("\n===== OUTPUT LINES =====")
    for l in output_lines:
        print(l)
    print("\n===== INPUT JSON =====")
    print(data)
    print("\n===== FINAL INPUT SECTION OUTPUT =====")
    print(final)
    return final

if __name__ == "__main__":
    run_input_layer_demo()
