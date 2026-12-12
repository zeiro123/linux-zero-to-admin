#!/usr/bin/env bash
# Fail on emoji and other pictographic characters anywhere in the repository.
set -euo pipefail
python3 - <<'PY'
import os
import sys

RANGES = [
    (0x1F300, 0x1FAFF), (0x1F000, 0x1F2FF), (0x2600, 0x27BF),
    (0x2B00, 0x2BFF), (0xFE0F, 0xFE0F), (0x1F1E6, 0x1F1FF),
]
SKIP = {'.git', '.build', 'node_modules'}
bad = []
for root, dirs, names in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for name in names:
        if not name.endswith(('.md', '.svg', '.yml', '.yaml', '.sh', '.py')):
            continue
        path = os.path.join(root, name)
        try:
            text = open(path, encoding='utf-8').read()
        except (OSError, UnicodeDecodeError):
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for ch in line:
                if any(lo <= ord(ch) <= hi for lo, hi in RANGES):
                    bad.append(f'{path}:{lineno}: U+{ord(ch):04X}')
for item in bad:
    print('FAIL emoji ' + item, file=sys.stderr)
print(f'{len(bad)} emoji or pictographic character(s) found')
sys.exit(1 if bad else 0)
PY
