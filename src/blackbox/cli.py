"""
Simple CLI to run blackbox transformations.

Usage:
    python -m src.blackbox.cli --data examples/input.json --rules examples/rules.txt --out results/output.json
"""

import argparse
import json
import sys
from typing import Optional
from src.blackbox.interface import transform_from_files, transform, BlackboxError
from src._internal.input_layer.json_loader import load_json_file
from src._internal.input_layer.script_reader import read_script_from_file

def _parse_args():
    p = argparse.ArgumentParser(prog="blackbox-transform", description="Run the Blackbox Data Transformer")
    p.add_argument("--data", "-d", required=False, help="Path to input JSON file")
    p.add_argument("--rules", "-r", required=False, help="Path to rules text file")
    p.add_argument("--out", "-o", required=False, help="Path to write output JSON")
    p.add_argument("--inline-data", "-D", required=False, help="Input JSON as string (alternative to --data)")
    p.add_argument("--inline-rules", "-R", required=False, help="Rules text as string (alternative to --rules)")
    return p.parse_args()

def main(argv: Optional[list] = None):
    args = _parse_args() if argv is None else _parse_args()
    try:
        # Determine source of data and rules
        if args.inline_data:
            data = json.loads(args.inline_data)
        elif args.data:
            data = load_json_file(args.data)
        else:
            print("Either --data or --inline-data must be provided", file=sys.stderr)
            return 2

        if args.inline_rules:
            rules_text = args.inline_rules
        elif args.rules:
            rules_text = "\n".join(read_script_from_file(args.rules))
        else:
            print("Either --rules or --inline-rules must be provided", file=sys.stderr)
            return 2

        # Run transformation
        final = transform(data, rules_text)

        # Print to stdout
        print(json.dumps(final, indent=2, ensure_ascii=False))

        # Optionally export
        if args.out:
            from src._internal.output_layer.exporters import export_json
            export_json(final, args.out)
            print(f"Saved output to {args.out}", file=sys.stderr)

        return 0

    except BlackboxError as e:
        print("Blackbox Error:", str(e), file=sys.stderr)
        return 1
    except Exception as e:
        print("Unexpected Error:", str(e), file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
