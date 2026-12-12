#!/usr/bin/env python3
"""Extract every Mermaid block into a directory so it can be rendered.

Usage: python3 scripts/extract-mermaid.py <output-dir>

Called by scripts/check-mermaid.sh; kept separate so the extraction can be
inspected or reused without a Mermaid installation.
"""
import os
import re
import sys

FENCE = re.compile(r"```mermaid\n(.*?)```", re.S)
SKIP = {".git", ".build", "node_modules", "templates"}


def main():
    if len(sys.argv) != 2:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    count = 0
    for root, dirs, names in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in sorted(names):
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            text = open(path, encoding="utf-8").read()
            for i, block in enumerate(FENCE.findall(text), 1):
                count += 1
                slug = os.path.basename(path)[:-3]
                dest = os.path.join(out, f"{slug}-{i}.mmd")
                with open(dest, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(block)
    print(count)
    return 0


if __name__ == "__main__":
    sys.exit(main())
