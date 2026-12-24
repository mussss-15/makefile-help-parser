#!/usr/bin/env python3
"""Extract documented targets from Makefiles and print a formatted summary."""

import argparse
import re
import sys
from pathlib import Path

TARGET_RE = re.compile(r"^([a-zA-Z0-9_.-]+):.*?##\s*(.+)$")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="List Makefile targets documented with '## description' comments."
    )
    parser.add_argument("makefile", nargs="?", default="Makefile", help="Path to Makefile (default: Makefile).")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    path = Path(args.makefile)
    if not path.is_file():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    targets = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        m = TARGET_RE.match(line)
        if m:
            targets.append((m.group(1), m.group(2).strip()))

    if not targets:
        print("No documented targets found (use 'target: ## description').")
        return 0

    width = max(len(t[0]) for t in targets) + 2
    for name, desc in sorted(targets):
        print(f"{name:<{width}} {desc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
