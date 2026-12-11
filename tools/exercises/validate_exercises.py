#!/usr/bin/env python3
"""Validate Markdown exercise files with YAML front matter against the shared schema."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker


def load_front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("missing YAML front matter opening delimiter")
    parts = text.split("\n---", 1)
    if len(parts) != 2:
        raise ValueError("missing YAML front matter closing delimiter")
    data = yaml.safe_load(parts[0][4:])
    if not isinstance(data, dict):
        raise ValueError("front matter must be a YAML mapping")
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, required=True,
                        help="Path to the subject repository, e.g. a clone of matte")
    parser.add_argument("--schema", type=Path, default=Path(__file__).resolve().parents[2]
                        / "schemas" / "exercise.schema.json")
    parser.add_argument("--pattern", default="exercises/**/*.md")
    args = parser.parse_args()

    if not args.schema.is_file():
        print(f"ERROR: schema not found: {args.schema}", file=sys.stderr)
        return 2
    if not args.repo_root.is_dir():
        print(f"ERROR: repository directory not found: {args.repo_root}", file=sys.stderr)
        return 2

    import json
    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    files = sorted(args.repo_root.glob(args.pattern))
    if not files:
        print(f"No exercise files matched: {args.pattern}")
        return 0

    failures = 0
    for path in files:
        relative = path.relative_to(args.repo_root)
        try:
            record = load_front_matter(path)
            errors = sorted(validator.iter_errors(record),
                            key=lambda error: list(error.absolute_path))
            if errors:
                failures += 1
                for error in errors:
                    location = ".".join(str(part) for part in error.absolute_path) or "<root>"
                    print(f"FAIL {relative}:{location}: {error.message}")
            else:
                print(f"OK   {relative} [{record.get('id')}]")
        except Exception as exc:
            failures += 1
            print(f"FAIL {relative}: {exc}")

    print(f"\nChecked {len(files)} file(s): {len(files) - failures} valid, {failures} invalid.")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
