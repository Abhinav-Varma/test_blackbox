from src._internal.output_layer.renderer import evaluate_expression, render_output
from src._internal.models.output_models import OutputField, OutputSpec

def test_evaluate_expressions():
    intermediate = {
        "address": {"value": "123 A St", "part1": "123 A St", "part2": "Cityland"},
        "pincode": {"value": "560100", "state": "Karnataka"}
    }

    # dotted path
    assert evaluate_expression(intermediate, "address.part1") == "123 A St"

    # direct field -> returns value
    assert evaluate_expression(intermediate, "pincode") == "560100"

    # quoted literal
    assert evaluate_expression(intermediate, '"Hello"') == "Hello"

    # join expression
    out = evaluate_expression(intermediate, 'join address.part1 ", " address.part2')
    assert out == "123 A St, Cityland"

    # unknown path returns empty string
    assert evaluate_expression(intermediate, "address.part3") == ""

def test_render_output():
    intermediate = {
        "address": {"value": "123 A St", "part1": "123 A St", "part2": "Cityland"},
        "pincode": {"value": "560100", "state": "Karnataka"}
    }

    spec = OutputSpec(fields=[
        OutputField(target="line1", expression="address.part1"),
        OutputField(target="state", expression="pincode.state"),
        OutputField(target="greeting", expression='"Hi"'),
        OutputField(target="combined", expression='join address.part1 ", " address.part2')
    ])

    final = render_output(intermediate, spec)
    assert final["line1"] == "123 A St"
    assert final["state"] == "Karnataka"
    assert final["greeting"] == "Hi"
    assert final["combined"] == "123 A St, Cityland"
