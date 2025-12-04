# 📦 Blackbox Data Transformer

### **A Modular, DSL-Driven, Pluggable Data Transformation Engine**

---

## 🚀 Overview

**Blackbox Data Transformer** is a fully modular, rule-driven system that transforms input data (JSON → JSON) using a human-readable, non-technical scripting language (DSL).

It is designed so **non-technical users can define transformations** without writing code, while developers can extend the transformation engine using modular rule plugins.


✔ No complicated configs
✔ Fully deterministic
✔ Black-box execution pipeline
✔ Extensible with your own custom rules

---

## 🧠 Key Features

### **🔹 1. Human-Friendly DSL**

Users describe how they want the data transformed using simple rule lines:

```
RULE address split length 50 parts 3
RULE name pascal
RULE email remove characters true

OUTPUT line1 = address.part1
OUTPUT line2 = address.part2
OUTPUT fullname = name
OUTPUT summary = join name ", " city.value
```

### **🔹 2. Pure Black-Box Processing**

The pipeline is entirely encapsulated:

```
INPUT → PARSING → MODEL VALIDATION → ENGINE → OUTPUT RENDERER → JSON
```

### **🔹 3. Modular Rule Plugins**

Add your own rules simply by dropping a file into:

```
src/_internal/rules/
```

and calling:

```python
register_rule("rule_name", function_reference)
```

### **🔹 4. CLI-Friendly + .env Support**

Run transformations using:

```bash
python run_blackbox.py --data examples/input.json --rules examples/rules.txt
```

### **🔹 5. Full Pydantic Validation**

Incorrect DSL usage results in clean validation errors.

---

## 📁 Project Structure

```
project/
│
├── README.md
├── run_blackbox.py
├── .env
├── src/
│   ├── blackbox/
│   │   ├── __init__.py
│   │   ├── interface.py
│   │   └── cli.py
│   │
│   ├── _internal/
│   │   ├── input_layer/
│   │   │   ├── script_reader.py
│   │   │   ├── section_splitter.py
│   │   │   ├── tokenizer.py
│   │   │   └── json_loader.py
│   │   │
│   │   ├── parser/
│   │   │   ├── rule_parser.py
│   │   │   ├── output_parser.py
│   │   │   ├── param_extractor.py
│   │   │   └── keyword_validator.py
│   │   │
│   │   ├── models/
│   │   │   ├── rule_models.py
│   │   │   └── output_models.py
│   │   │
│   │   ├── engine/
│   │   │   ├── registry.py
│   │   │   ├── transform_executor.py
│   │   │   ├── intermediate_builder.py
│   │   │   └── output_evaluator.py
│   │   │
│   │   └── rules/
│   │       ├── split.py
│   │       ├── pascal_case.py
│   │       ├── camel_case.py
│   │       ├── remove_special.py
│   │       └── lookup.py
│   │
│   └── tests/
│       ├── test_input_layer.py
│       ├── test_processing_layer.py
│       ├── test_engine.py
│       ├── test_output_evaluator.py
│       └── test_blackbox.py
│
└── examples/
    ├── input.json
    └── rules.txt
```

---

## ⚙ Processing Pipeline Architecture

```
          ┌──────────────────┐
          │   User Script    │
          └────────┬─────────┘
                   │
             parse + clean
                   │
          ┌────────▼────────┐
          │  RULE section   │----→ Rule Parser → Pydantic → RuleList
          └────────┬────────┘
                   │
          ┌────────▼────────┐
          │ OUTPUT section  │----→ Output Parser → Pydantic → OutputSpec
          └────────┬────────┘
                   │
                   ▼
          ┌──────────────────┐
          │ Input JSON Loader│
          └────────┬─────────┘
                   ▼
          ┌──────────────────┐
          │ Transformation   │ (rule registry + executor)
          └────────┬─────────┘
                   ▼
          ┌──────────────────┐
          │ Intermediate Tree│
          └────────┬─────────┘
                   ▼
          ┌──────────────────┐
          │ Output Renderer  │
          └────────┬─────────┘
                   ▼
               Final JSON
```

---

# 🧪 Example

### **Input JSON**

```json
{
  "address": "123 Sample Road, Near Park, Bangalore, Karnataka, India",
  "name": "john doe",
  "email": "john.doe!@example.com",
  "city": "bangalore south",
  "pincode": "560100"
}
```

### **Rules (rules.txt)**

```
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
```

### **Output JSON**

```json
{
  "address_line_1": "123 Sample Road, Near Park, Bangalore",
  "address_line_2": "Karnataka, India",
  "formatted_name": "JohnDoe",
  "cleaned_email": "johndoeexamplecom",
  "city_formatted": "bangaloreSouth",
  "state": "Karnataka",
  "district": "Bangalore Urban",
  "full_address": "123 Sample Road, Near Park, Bangalore, Karnataka, India"
}
```

---

# 🏃 Running the blackbox

### **1. Put your project path in `.env`**

```
BLACKBOX_PATH= <Enter project src path>
PYTHONPATH=${BLACKBOX_PATH}
```

### **2. Use the launcher**

```
python run_blackbox.py --data examples/input.json --rules examples/rules.txt
```

You may also specify inline rules:

```
python run_blackbox.py -D "{\"name\":\"john\"}" -R "RULE name pascal\nOUTPUT x = name"
```

---

# 🧩 Adding New Rules (Plugins)

To create a new rule, e.g. **uppercase**, create:

```
src/_internal/rules/uppercase.py
```

```python
from src._internal.engine.registry import register_rule

def uppercase_rule(field, value, params, intermediate):
    text = value or ""
    intermediate[field]["value"] = text.upper()

register_rule("uppercase", uppercase_rule)
```

Now you can use:

```
RULE name uppercase
```

No engine changes required.
No parsing changes required.
Just drop the file.

---

# 🧪 Running Tests

From project root:

```
python -m tests.test_blackbox
```

Or run the full suite:

```
python -m pytest -q
```

(If pytest is installed.)

---
