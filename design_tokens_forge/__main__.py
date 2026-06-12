"""Command-line entry point: ``python3 -m design_tokens_forge brand.json --out dist``."""

from __future__ import annotations

import argparse
import json
import os
import sys

from .forge import forge


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="design_tokens_forge",
        description="Convert a brand definition into developer-ready design tokens.",
    )
    parser.add_argument("brand", help="path to the brand definition JSON file")
    parser.add_argument(
        "--out", default="dist", help="output directory for generated tokens (default: dist)"
    )
    args = parser.parse_args(argv)

    try:
        with open(args.brand, encoding="utf-8") as handle:
            brand = json.load(handle)
    except FileNotFoundError:
        print(f"error: brand file not found: {args.brand}", file=sys.stderr)
        return 1
    except json.JSONDecodeError as exc:
        print(f"error: invalid JSON in {args.brand}: {exc}", file=sys.stderr)
        return 1

    if not isinstance(brand, dict):
        print("error: brand definition must be a JSON object", file=sys.stderr)
        return 1

    os.makedirs(args.out, exist_ok=True)
    for filename, contents in forge(brand).items():
        path = os.path.join(args.out, filename)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(contents)
        print(f"wrote {path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
